import os
from dotenv import load_dotenv
from crewai import Agent
from langchain_google_genai import ChatGoogleGenerativeAI

# 1. Load the variables from the .env file
load_dotenv()

# 2. Initialize Gemini correctly
# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", # Try adding "models/" if this still fails: "models/gemini-1.5-flash"
    google_api_key=os.getenv("GOOGLE_API_KEY") 
)

# --- Rest of your code remains the same ---

# Define 5 distinct Agents
researcher = Agent(
    role='Market Researcher',
    goal='Gather deep insights on {topic}',
    backstory='An expert at finding niche data and verifying facts.',
    llm=llm,
    allow_delegation=False
)

analyst = Agent(
    role='Data Analyst',
    goal='Identify patterns and risks in the research provided',
    backstory='A logic-driven professional who specializes in SWOT analysis.',
    llm=llm,
    allow_delegation=False
)

writer = Agent(
    role='Technical Writer',
    goal='Create a structured report from the analysis',
    backstory='Skilled at explaining complex topics simply and clearly.',
    llm=llm,
    allow_delegation=False
)

editor = Agent(
    role='Quality Assurance',
    goal='Ensure the report is professional and error-free',
    backstory='A perfectionist with a focus on grammar and professional tone.',
    llm=llm,
    allow_delegation=False
)

manager = Agent(
    role='Project Coordinator',
    goal='Finalize the delivery and ensure all requirements are met',
    backstory='The bridge between the AI agents and the final user.',
    llm=llm,
    allow_delegation=True
)