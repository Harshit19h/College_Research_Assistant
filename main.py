
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

# Try to import optional dependencies; provide safe fallbacks so the script
# can run even if `streamlit` or `langchain_anthropic` are not installed.
try:
    import streamlit as st
    HAS_STREAMLIT = True
except Exception:
    HAS_STREAMLIT = False

try:
    from langchain_anthropic import ChatAnthropic
    HAS_ANTHROPIC = True
except Exception:
    HAS_ANTHROPIC = False

parser = StrOutputParser()

def generate_points(college_name: str) -> str:
    """Generate 5 summary points for a college. Uses Anthropic if available,
    otherwise returns a placeholder list so the script doesn't error.
    """
    if HAS_ANTHROPIC:
        try:
            model = ChatAnthropic(model="claude-haiku-4-5")
            return model.invoke(college_name)
        except Exception as e:
            return f"Anthropic invocation failed: {e}"
    # Fallback: return simple placeholder points
    points = [f"{i+1}. {college_name} — notable point placeholder." for i in range(5)]
    return "\n".join(points)


if HAS_STREAMLIT:
    st.header("College Research Assistant")
    college_name = st.selectbox("You have to generate 5 points on the college:", ["Harvard University", "Stanford University", "LPU"])
    if st.button("Research"):
        response = generate_points(college_name)
        st.write(response)
else:
    # CLI fallback so the file can be run directly without streamlit installed.
    print("College Research Assistant (CLI mode)")
    college_name = input("Enter college name (or press Enter for 'Harvard University'): ") or "Harvard University"
    print(generate_points(college_name))
