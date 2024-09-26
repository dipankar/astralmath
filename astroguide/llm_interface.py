from openai import OpenAI

class VedicAstrologyExpert:
    def __init__(self, personality):
        self.personality = personality
        self.name = personality['name']
        self.style = personality['style']
        self.prompt = personality['prompt']

    def get_interpretation(self, chart, query):
        system_prompt = f"""
        {self.prompt}
        You have been provided with a Vedic astrology chart and its interpretation. 
        Use this information to answer the user's query about their chart. 
        Always refer back to the specific details in the provided data when giving interpretations or advice.
        """

        chart_data = chart.prepare_chart_data()
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Chart data: {chart_data}"},
            {"role": "user", "content": query}
        ]
        client = OpenAI()

        response = client.chat.completions.create(
            model="gpt-4o",
            messages=messages
        )

        return f"{self.name}: {response.choices[0].message.content}"
