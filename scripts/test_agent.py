from app.agent.loop import run_agent

question1 = "What is 13% of 5645?"
question2 = "What is 100 divided by zero?"
question3 = "What is 3 to the power of 3?"
question4 = "What is 2 plus 'abc'?"
question5 = "What is 2 plus 3?"
question6 = "Add 2 and 3 and then plus 4?"

run_agent(question1)
run_agent(question2)
run_agent(question3)
run_agent(question4)
run_agent(question5)
run_agent(question6)

run_agent("What is 3 to the power of 3?")
run_agent("Can you calculate 3 raised to the power of 3?")