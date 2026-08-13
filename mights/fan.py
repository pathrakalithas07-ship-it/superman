import os
from openai import OpenAI
from dotenv import load_dotenv
from superman import jds  # your data dict

load_dotenv()

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY")
)

# Clear, consistent system prompt
system_prompt = """
You are an expert Python developer. Generate a complete, runnable Streamlit dashboard script.

The script must:
- Import streamlit, pandas, plotly.express, and plotly.graph_objects.
- Define a function `create_streamlit_dashboard` with parameters as described below.
- Include the default data (a dictionary) inside the function (convert it to a pandas DataFrame) – do NOT rely on an external variable.
- Call the function inside `if __name__ == "__main__":` with default arguments so that running the script launches the dashboard.
- Use the default values from the original dashboard (the data we provide) so that no arguments are needed.
- Follow the exact layout, metrics, charts, and styling as in the original dashboard.

Make sure the script is self‑contained and works immediately when saved and run with `streamlit run`.
"""

user_content = f"""
Here is the data for the dashboard (dict):

{jds}

Use this data to build the default DataFrame inside the function.
"""

completion = client.chat.completions.create(
    model="openai/gpt-oss-20b",  # or "mixtral-8x7b-32768"
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_content}
    ],
    temperature=0.7,
    top_p=1,
    stream=False
)

generated_code = completion.choices[0].message.content

# Clean up markdown code fences
generated_code = generated_code.replace("```python", "").replace("```", "").strip()

# Ensure the output directory exists
output_dir = r"C:\Users\ATL\Downloads\mights"
os.makedirs(output_dir, exist_ok=True)

output_path = os.path.join(output_dir, "news.py")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(generated_code)

print(f"Generated script saved to {output_path}")

# Run the streamlit app
result = os.system(f"streamlit run {output_path}")
print(f"Streamlit exited with code: {result}")