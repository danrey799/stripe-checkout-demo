# 💳 Stripe Checkout Integration Demo

A complete Python Flask application demonstrating Stripe payment integration with webhooks for secure e-commerce checkout.

## 🎯 Project Overview

This project showcases a production-ready Stripe payment integration featuring:
- ✅ Secure Stripe Checkout Sessions
- ✅ Webhook handling for payment events
- ✅ Multiple product/pricing tiers
- ✅ Modern, responsive UI
- ✅ Success and cancellation pages
- ✅ Test mode ready

**Built for**: Upwork projects, portfolio showcase, and learning payment API integration

## 🚀 Features

- **Stripe Checkout Integration**: Secure hosted checkout page
- **Webhook Handler**: Process payment events in real-time
- **Multiple Products**: Support for different pricing tiers
- **Payment Confirmation**: Beautiful success/cancel pages
- **Test Mode**: Safe testing with Stripe test cards
- **Clean Code**: Well-documented, production-ready code

## 🛠️ Tech Stack

- **Backend**: Python 3.8+, Flask
- **Payment Processing**: Stripe API
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Environment Management**: python-dotenv

## 📋 Prerequisites

- Python 3.8 or higher
- Stripe account (free at stripe.com)
- Basic knowledge of Python and web development

## ⚙️ Installation & Setup

### 1. Clone or Download the Project

```bash
cd stripe-checkout-demo
```

### 2. Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Get Your Stripe Keys

1. Go to [https://dashboard.stripe.com/register](https://dashboard.stripe.com/register)
2. Create a free account
3. Navigate to **Developers → API Keys**
4. Copy your **Publishable key** (starts with `pk_test_`)
5. Copy your **Secret key** (starts with `sk_test_`)

### 5. Configure Environment Variables

```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your Stripe keys
```

Your `.env` file should look like:
```
STRIPE_PUBLISHABLE_KEY=pk_test_your_actual_key_here
STRIPE_SECRET_KEY=sk_test_your_actual_secret_key_here
STRIPE_WEBHOOK_SECRET=whsec_your_webhook_secret_here
FLASK_ENV=development
FLASK_DEBUG=True
```

**Note**: You can skip `STRIPE_WEBHOOK_SECRET` for now - we'll set it up later.

### 6. Run the Application

```bash
python app.py
```

The app will start at: **http://localhost:5000**

## 🧪 Testing Payments

Use these Stripe test cards (no real charges):

| Card Number | Scenario |
|-------------|----------|
| `4242 4242 4242 4242` | Successful payment |
| `4000 0025 0000 3155` | Requires authentication |
| `4000 0000 0000 9995` | Declined card |

- Use any **future expiry date** (e.g., 12/25)
- Use any **3-digit CVC** (e.g., 123)
- Use any **ZIP code** (e.g., 12345)

## 🔔 Setting Up Webhooks (Optional but Recommended)

Webhooks let your app receive real-time payment updates from Stripe.

### For Local Development (Using Stripe CLI):

1. **Install Stripe CLI**: [https://stripe.com/docs/stripe-cli](https://stripe.com/docs/stripe-cli)

2. **Login to Stripe**:
```bash
stripe login
```

3. **Forward webhooks to your local server**:
```bash
stripe listen --forward-to localhost:5000/webhook
```

4. **Copy the webhook secret** (starts with `whsec_`) and add it to your `.env` file

5. **Trigger a test event**:
```bash
stripe trigger payment_intent.succeeded
```

### For Production:

1. Deploy your app to a server with HTTPS
2. Go to Stripe Dashboard → **Developers → Webhooks**
3. Click **Add endpoint**
4. Enter your webhook URL: `https://yourdomain.com/webhook`
5. Select events to listen for (e.g., `checkout.session.completed`)
6. Copy the webhook signing secret to your `.env`

## 📁 Project Structure

```
stripe-checkout-demo/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
├── .env                   # Your actual env vars (not in git)
├── templates/
│   ├── base.html         # Base template
│   ├── index.html        # Product listing page
│   ├── success.html      # Payment success page
│   └── cancel.html       # Payment cancelled page
└── README.md             # This file
```

## 🎨 Customization

### Change Products/Pricing

Edit the `PRODUCTS` dictionary in `app.py`:

```python
PRODUCTS = {
    'your-product': {
        'name': 'Your Product Name',
        'price': 1999,  # Price in cents ($19.99)
        'description': 'Your description',
        'features': ['Feature 1', 'Feature 2']
    }
}
```

### Modify Styling

Edit the `<style>` sections in the template files:
- `templates/base.html` - Global styles
- `templates/index.html` - Product cards
- `templates/success.html` - Success page
- `templates/cancel.html` - Cancel page

## 🚨 Common Issues & Solutions

### Issue: "Invalid API Key"
**Solution**: Check that your Stripe keys in `.env` are correct and properly formatted.

### Issue: Webhook signature verification failed
**Solution**: Make sure `STRIPE_WEBHOOK_SECRET` in `.env` matches your Stripe CLI or Dashboard webhook secret.

### Issue: Port 5000 already in use
**Solution**: Change the port in `app.py`: `app.run(debug=True, port=5001)`

### Issue: Module not found
**Solution**: Make sure your virtual environment is activated and dependencies are installed.

## 📚 Learn More

- [Stripe API Documentation](https://stripe.com/docs/api)
- [Stripe Checkout Guide](https://stripe.com/docs/payments/checkout)
- [Stripe Webhooks](https://stripe.com/docs/webhooks)
- [Flask Documentation](https://flask.palletsprojects.com/)

## 🎯 Next Steps for Portfolio/Upwork

1. **Deploy it**: Use Heroku, Railway, or DigitalOcean
2. **Add database**: Store orders in PostgreSQL/MongoDB
3. **Email confirmations**: Use SendGrid or Mailgun
4. **User accounts**: Add authentication
5. **Admin dashboard**: View orders and customers
6. **Subscriptions**: Implement recurring billing

## 📝 License

This is a demo project - feel free to use it for learning and portfolio purposes.

## 🤝 Contributing

This is a learning project, but suggestions are welcome!

## 📧 Contact

Built as a learning project for API integration practice.

---

**⭐ If this helped you learn Stripe integration, consider using it in your portfolio!**
