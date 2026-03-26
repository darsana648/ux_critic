import streamlit as st
import time

st.set_page_config(page_title="AI UX Critic", layout="wide")

# -----------------------------
# Tailwind CDN
# -----------------------------
st.markdown("""
<script src="https://cdn.tailwindcss.com"></script>
""", unsafe_allow_html=True)

# -----------------------------
# HEADER
# -----------------------------
st.markdown("""
<div class="text-center mt-10">
    <h1 class="text-4xl font-bold text-gray-900">AI Website UX Critic</h1>
    <p class="text-gray-500 mt-2">Analyze your idea and get UX insights, structure, and features</p>
</div>
""", unsafe_allow_html=True)

# -----------------------------
# INPUT
# -----------------------------
website_idea = st.text_area("", placeholder="Describe your website idea...", height=150)

analyze = st.button("Analyze UX")

# -----------------------------
# FUNCTION: UX SCORE
# -----------------------------
def calculate_score(text):
    score = 50

    if any(word in text for word in ["sell", "shop", "product"]):
        score += 15
    if "blog" in text:
        score += 10
    if any(word in text for word in ["customize", "personalize"]):
        score += 10
    if any(word in text for word in ["eco", "sustainable"]):
        score += 5

    return min(score, 100)

# -----------------------------
# MAIN LOGIC
# -----------------------------
if analyze:
    if not website_idea.strip():
        st.warning("Please enter a website idea")
    else:
        text = website_idea.lower()

        # Loading effect
        with st.spinner("Analyzing UX..."):
            time.sleep(1.5)

        suggestions = []
        pages = []
        features = []

        # E-commerce
        if any(word in text for word in ["sell", "shop", "store", "ecommerce", "e-commerce", "product"]):
            suggestions.extend([
                "Simplify checkout flow to reduce drop-offs",
                "Highlight key products and offers on homepage",
                "Ensure fast and mobile-friendly browsing",
                "Provide transparent shipping and return policies",
                "Use clear product categorization"
            ])

            pages.extend([
                "Home", "Shop", "Product Details", "Cart",
                "Checkout", "Orders", "Profile"
            ])

            features.extend([
                "Search", "Filters", "Wishlist",
                "Add to Cart", "Secure Payment",
                "Order Tracking", "Reviews"
            ])

        # Blog
        if "blog" in text:
            suggestions.append("Structure blog with categories and readable layout")
            pages.append("Blog")
            features.extend(["Search Articles", "Comments", "Related Posts"])

        # Customization
        if any(word in text for word in ["customize", "personalize"]):
            suggestions.append("Add real-time product customization preview")
            pages.append("Customization Tool")
            features.extend(["Live Preview", "Save Design"])

        # Fallback
        if not suggestions:
            suggestions = [
                "Use clear navigation and structure",
                "Ensure mobile responsiveness",
                "Use strong call-to-actions",
                "Maintain consistent design system",
                "Optimize loading speed"
            ]
            pages = ["Home", "About"]
            features = ["Responsive UI", "Navigation Menu"]

        # -----------------------------
        # UX SCORE
        # -----------------------------
        score = calculate_score(text)

        st.markdown(f"""
        <div class="mt-8 p-6 bg-white shadow-lg rounded-xl text-center">
            <h2 class="text-xl font-semibold">UX Score</h2>
            <p class="text-4xl font-bold text-indigo-600 mt-2">{score}/100</p>
        </div>
        """, unsafe_allow_html=True)

        # -----------------------------
        # RESULTS (3 COLUMNS)
        # -----------------------------
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown(f"""
            <div class="bg-white shadow-lg rounded-xl p-6">
                <h2 class="text-lg font-semibold mb-4">UX Suggestions</h2>
                {"".join([f"<p class='text-gray-600 mb-2'>• {s}</p>" for s in suggestions])}
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="bg-white shadow-lg rounded-xl p-6">
                <h2 class="text-lg font-semibold mb-4">Suggested Pages</h2>
                {"".join([f"<p class='text-gray-600 mb-2'>• {p}</p>" for p in pages])}
            </div>
            """, unsafe_allow_html=True)

        with col3:
            st.markdown(f"""
            <div class="bg-white shadow-lg rounded-xl p-6">
                <h2 class="text-lg font-semibold mb-4">Features</h2>
                {"".join([f"<p class='text-gray-600 mb-2'>• {f}</p>" for f in features])}
            </div>
            """, unsafe_allow_html=True)