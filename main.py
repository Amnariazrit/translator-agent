# pip install openai-agents
# pip install python-dotenv
from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, RunConfig
from dotenv import load_dotenv
import os

load_dotenv()

gemini_api_key = os.getenv("GEMINI_API_KEY")
print(gemini_api_key)
# Check if the API key is present; if not, raise an error
if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY environment variable is not set. Please set it in your .env file.")

#Reference: https://ai.google.dev/gemini-api/docs/openai
external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=external_client
)

config = RunConfig(
    model=model,
    model_provider=external_client,
    tracing_disabled=True
)

# Translator Agent
translator = Agent(
    name = 'Translator Agent',
    instructions= 
    """
    You are a translator agent. Your task is to translate Urdu ito English.
    """
)

response = Runner.run_sync(
    translator,
    input = """آج کا پیغام:
“مسکراہٹ صدقہ ہے، اور سب سے بہترین رشتے وہ ہوتے ہیں
 جو دل سے نبھائے جاتے ہیں۔ زندگی چھوٹی ہے، محبت اور خلوص سے جئیں۔” 🌸""",
    run_config = config
    )
print(response.final_output)
