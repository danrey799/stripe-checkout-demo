import os
import stripe
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('FLASK_SECRET_KEY', 'dev-secret-key')

# Stripe configuration
stripe.api_key = os.getenv('STRIPE_SECRET_KEY')
STRIPE_PUBLISHABLE_KEY = os.getenv('STRIPE_PUBLISHABLE_KEY')
STRIPE_WEBHOOK_SECRET = os.getenv('STRIPE_WEBHOOK_SECRET')

# Sample products (in a real app, this would be a database)
PRODUCTS = {
    'basic': {
        'name': 'Basic Plan',
        'price': 999,  # Price in cents ($9.99)
        'description': 'Perfect for individuals getting started',
        'features': ['5 Projects', 'Basic Support', '1 User']
    },
    'pro': {
        'name': 'Pro Plan',
        'price': 2999,  # Price in cents ($29.99)
        'description': 'For growing teams and businesses',
        'features': ['Unlimited Projects', 'Priority Support', '5 Users', 'Advanced Analytics']
    },
    'enterprise': {
        'name': 'Enterprise Plan',
        'price': 9999,  # Price in cents ($99.99)
        'description': 'For large organizations',
        'features': ['Unlimited Everything', '24/7 Support', 'Unlimited Users', 'Custom Integrations']
    }
}


@app.route('/')
def index():
    """Homepage showing available products"""
    return render_template('index.html', products=PRODUCTS, stripe_key=STRIPE_PUBLISHABLE_KEY)


@app.route('/create-checkout-session', methods=['POST'])
def create_checkout_session():
    """Create a Stripe Checkout Session"""
    try:
        data = request.get_json()
        product_id = data.get('product_id')
        
        if product_id not in PRODUCTS:
            return jsonify({'error': 'Invalid product'}), 400
        
        product = PRODUCTS[product_id]
        
        # Create Stripe Checkout Session
        checkout_session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[
                {
                    'price_data': {
                        'currency': 'usd',
                        'unit_amount': product['price'],
                        'product_data': {
                            'name': product['name'],
                            'description': product['description'],
                        },
                    },
                    'quantity': 1,
                },
            ],
            mode='payment',
            success_url=request.url_root + 'success?session_id={CHECKOUT_SESSION_ID}',
            cancel_url=request.url_root + 'cancel',
            metadata={
                'product_id': product_id
            }
        )
        
        return jsonify({'sessionId': checkout_session.id})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/webhook', methods=['POST'])
def webhook():
    """Handle Stripe webhook events"""
    payload = request.get_data(as_text=True)
    sig_header = request.headers.get('Stripe-Signature')
    
    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, STRIPE_WEBHOOK_SECRET
        )
    except ValueError:
        return jsonify({'error': 'Invalid payload'}), 400
    except stripe.error.SignatureVerificationError:
        return jsonify({'error': 'Invalid signature'}), 400
    
    # Handle the event
    if event['type'] == 'checkout.session.completed':
        session = event['data']['object']
        handle_successful_payment(session)
    elif event['type'] == 'payment_intent.succeeded':
        payment_intent = event['data']['object']
        print(f'Payment succeeded: {payment_intent["id"]}')
    elif event['type'] == 'payment_intent.payment_failed':
        payment_intent = event['data']['object']
        print(f'Payment failed: {payment_intent["id"]}')
    
    return jsonify({'status': 'success'}), 200


def handle_successful_payment(session):
    """Handle successful payment - fulfill order, send email, etc."""
    customer_email = session.get('customer_details', {}).get('email')
    product_id = session.get('metadata', {}).get('product_id')
    
    print(f'Payment successful!')
    print(f'Customer email: {customer_email}')
    print(f'Product purchased: {product_id}')
    
    # Here you would typically:
    # - Save order to database
    # - Send confirmation email
    # - Provision access to service
    # - Update user account
    
    return True


@app.route('/success')
def success():
    """Payment success page"""
    session_id = request.args.get('session_id')
    
    if session_id:
        try:
            session = stripe.checkout.Session.retrieve(session_id)
            return render_template('success.html', session=session)
        except Exception as e:
            return render_template('success.html', error=str(e))
    
    return render_template('success.html')


@app.route('/cancel')
def cancel():
    """Payment cancelled page"""
    return render_template('cancel.html')


if __name__ == '__main__':
    app.run(debug=True, port=5000)
