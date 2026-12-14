from dotenv import load_dotenv
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from ddgs import DDGS
import os
import asyncio

load_dotenv()

model = OpenAIChatCompletionClient(model="gpt-4o-mini")

def search_weather_news(city: str)-> str:
    """User will ask the weather news for the specific city and this function will use
    DuckDuckGo search to search for the weather and return the results for the agent
    to summarize"""

    return str(DDGS().news(query=f"{city} weather today", max_results=5))
city = str(input("Enter city name:"))
agent = AssistantAgent(name="Weather_news",
                        model_client=model,
                        tools=[search_weather_news],
                        reflect_on_tool_use = True,
                        system_message="Fetch the weather forecast result in 3 lines by using the 'search_weather_news' tool only "
                        "'Line 1': Weather prediction"
                        "'Line 2': Mention current Temparature and climatic suituation"
                        "'Line 3': How long is this suituation gonna continue"
                        
                )

async def main():
    await Console(agent.run_stream(task= f"Provide the latest weather forecasting for {city}"))
    await model.close()

asyncio.run(main())


