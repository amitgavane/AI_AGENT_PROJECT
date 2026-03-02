from crewai import Task

def create_tasks(topic, researcher, analyst, writer, editor, manager):
    return [
        Task(description=f"Find top 5 trends in {topic}.", agent=researcher, expected_output="List of 5 trends."),
        Task(description="Assess the pros and cons of these trends.", agent=analyst, expected_output="A brief SWOT analysis."),
        Task(description="Write a detailed article based on the SWOT.", agent=writer, expected_output="A 4-paragraph article."),
        Task(description="Proofread and format the article.", agent=editor, expected_output="Final formatted Markdown text."),
        Task(description="Verify if the output matches the user's initial request.", agent=manager, expected_output="Verified Final Report.")
    ]