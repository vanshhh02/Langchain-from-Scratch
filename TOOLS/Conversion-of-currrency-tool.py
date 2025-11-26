from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
import requests

@tool
def get_conversion_factor(base_currency: str ,target_currency:str) -> float:
    """this fuction fetches the currency conversion factor with thw base currency and taget currency"""
    url = f'https://v6.exchangerate-api.com/v6/235c83cffee6893423e70d3f/pair/{base_currency}/{target_currency}'

    response = requests.get(url)

    return response.json()

print(get_conversion_factor.invoke({'base_currency':'USD','target_currency':'INR'}))
