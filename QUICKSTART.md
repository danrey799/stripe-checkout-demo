# ⚡ Quick Start Guide - Get Running in 10 Minutes

## Step 1: Get Stripe Keys (3 minutes)

1. Go to: https://dashboard.stripe.com/register
2. Sign up (it's free)
3. Click "Developers" in the left sidebar
4. Click "API keys"
5. Copy both keys:
   - **Publishable key** (starts with `pk_test_`)
   - **Secret key** (starts with `sk_test_`)

## Step 2: Setup Project (5 minutes)

### On Windows:
```bash
# Navigate to project
cd stripe-checkout-demo

# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
copy .env.example .env
```

### On Mac/Linux:
```bash
# Navigate to project
cd stripe-checkout-demo

# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
cp .env.example .env
```

## Step 3: Add Your Keys (1 minute)

Open `.env` file in a text editor and replace:

```
STRIPE_PUBLISHABLE_KEY=pk_test_YOUR_ACTUAL_KEY_HERE
STRIPE_SECRET_KEY=sk_test_YOUR_ACTUAL_SECRET_KEY_HERE
```

Save the file.

## Step 4: Run It! (1 minute)

```bash
python app.py
```

You should see:
```
* Running on http://127.0.0.1:5000
```

## Step 5: Test It

1. Open browser: http://localhost:5000
2. Click any "Buy Now" button
3. Use test card: `4242 4242 4242 4242`
4. Expiry: `12/28`
5. CVC: `123`
6. ZIP: `12345`
7. Click "Pay"
8. See success page! ✅

---

## 🚨 Troubleshooting

### "python: command not found"
Try `python3` instead of `python`

### "Module not found"
Make sure virtual environment is activated (you should see `(venv)` in your terminal)

### "Port 5000 already in use"
Edit `app.py` line at the bottom to:
```python
app.run(debug=True, port=5001)
```

### "Invalid API key"
Double-check your `.env` file has the correct keys with no extra spaces

---

## ✅ Success Checklist

- [ ] Python 3.8+ installed
- [ ] Stripe account created
- [ ] API keys copied
- [ ] Dependencies installed
- [ ] `.env` file configured
- [ ] App running on localhost:5000
- [ ] Test payment successful

---

## 🎯 What's Next?

1. **Explore the code** in `app.py`
2. **Modify products** - Change prices and features
3. **Push to GitHub** - Make it public
4. **Post on LinkedIn** - Use templates in LINKEDIN_POST.md
5. **Apply to Upwork jobs** - Start bidding!

---

## 💬 Need Help?

Common issues:
- Check that virtual environment is activated
- Make sure you're in the right directory
- Verify your Stripe keys are correct
- Try restarting the server

You got this! 🚀
