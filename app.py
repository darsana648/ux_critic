import streamlit as st

# -----------------------------
# Streamlit Page Config
# -----------------------------
st.set_page_config(
    page_title="AI Website UX Critic",
    page_icon="",
    layout="wide"
)

# -----------------------------
# UI: Title & Description
# -----------------------------
st.markdown(
    """
    <div style='text-align: center;'>
        <h1> AI Website UX Critic</h1>
        <p>Paste your website idea and get actionable UX suggestions, pages, features, and functions!</p>
    </div>
    """,
    unsafe_allow_html=True
)

# -----------------------------
# Input Area
# -----------------------------
website_idea = st.text_area(
    "Enter your website idea or description here:",
    placeholder="E.g., I want to create a website that sells eco-friendly clothes."
)

# -----------------------------
# UX Analysis Button
# -----------------------------
if st.button("Analyze UX"):
    if not website_idea.strip():
        st.warning("⚠️ Please enter a website idea!")
    else:
        text = website_idea.lower()

        suggestions = []
        pages = []
        features = []

        # --- Ecommerce / Selling ---
        if any(word in text for word in ["sell", "shop", "store", "ecommerce", "e-commerce", "product", "marketplace"]):
            suggestions.extend([
                " Simplify the checkout process and make it mobile-friendly.",
                " Highlight featured products, discounts, and deals on the homepage.",
                " Offer multiple payment options (cards, wallets, UPI, COD).",
                " Clearly show shipping options, delivery times, and return policies.",
                " Organize products by categories and filters for better navigation."
            ])
            pages.extend([
                "Home", "Shop / Products", "Product Details", "Cart", "Checkout",
                "Orders", "About Us", "Contact", "FAQ"
            ])
            features.extend([
                "Search Products", "Filter / Sort", "Wishlist", "Add to Cart",
                "Payment Gateway", "Order Tracking", "User Account", "Reviews / Ratings"
            ])

        # --- Blog / Content ---
        if any(word in text for word in ["blog", "articles", "news", "content"]):
            suggestions.extend([
                " Organize your blog with categories and a search bar for easy navigation.",
                " Add clear headings, summaries, and featured images for readability.",
                " Include internal links to related articles for better engagement."
            ])
            pages.append("Blog / Articles")
            features.extend([
                "Category Filter", "Search Bar", "Comments Section",
                "Related Articles", "Social Sharing Buttons"
            ])

        # --- Customization / Personalization ---
        if any(word in text for word in ["customize", "personalize", "design", "build", "configure"]):
            suggestions.extend([
                " Include an interactive customization tool with live previews.",
                " Allow users to save, share, or download their custom designs.",
                " Make the customization workflow intuitive and responsive."
            ])
            pages.append("Customization / Design Tool")
            features.extend([
                "Live Preview", "Save Design", "Share Design", "Download Design", "Step-by-Step Configurator"
            ])

        # --- Eco / Sustainable / Trust ---
        if any(word in text for word in ["eco", "sustainable", "green", "organic", "environment"]):
            suggestions.extend([
                " Show eco-friendly certifications and sustainability badges.",
                " Highlight environmental benefits and sustainable practices."
            ])
            pages.append("About / Sustainability")
            features.extend([
                "Eco Badges", "Sustainability Info", "Certifications", "Impact Stories"
            ])

        # --- Portfolio / Personal / SaaS ---
        if any(word in text for word in ["portfolio", "personal", "saas", "service", "software"]):
            suggestions.extend([
                " Highlight your services or projects clearly on the homepage.",
                " Add client testimonials and case studies to build credibility.",
                " Include clear call-to-actions for demos or inquiries."
            ])
            pages.extend(["Home", "Portfolio / Projects", "Services", "Testimonials", "Contact"])
            features.extend(["Contact Form", "Project Gallery", "Demo Scheduling", "Newsletter Signup"])

        # --- Fallback if no keywords matched ---
        if not suggestions:
            suggestions = [
                " Use a clean, simple homepage layout.",
                " Ensure mobile responsiveness and fast loading.",
                " Add clear navigation and call-to-action buttons.",
                " Use readable fonts and high-quality images.",
                " Include trust signals like testimonials or reviews."
            ]
            pages = ["Home", "About"]
            features = ["Responsive Design", "Clear Navigation", "Call-to-Actions"]

        # -----------------------------
        # Display UX Suggestions
        # -----------------------------
        st.success(" UX Improvement Suggestions:")
        for s in suggestions:
            st.markdown(s)

        # -----------------------------
        # Display Suggested Pages
        # -----------------------------
        st.info(" Suggested Pages for Your Website:")
        for p in pages:
            st.markdown(f"- {p}")

        # -----------------------------
        # Display Suggested Features / Functions
        # -----------------------------
        st.info(" Suggested Features / Functions:")
        for f in features:
            st.markdown(f"- {f}")

# -----------------------------
# Footer
# -----------------------------
st.markdown(
    """
    <hr>
    <p style='text-align: center; font-size:12px; color:gray;'>
        Developed by You | Free Version
    </p>
    """,
    unsafe_allow_html=True
)