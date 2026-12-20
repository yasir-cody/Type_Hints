# Combining Type Hints with OOP


class AIAgent():
    
    def __init__(self, name: str) -> None:
        self.name: str = name
        self._status: str = 'Active'

    @property
    def status(self) -> str:
        return self._status

    @status.setter
    def status(self, new_status: str) -> None:
        if new_status in ['Active', 'Paused', 'Offline']:
            self._status = new_status
        else:
            raise ValueError("Invalid agent status.")


agent = AIAgent('Programmer')

print(agent.status)

agent.status = 'Offline'

print(agent.status)











# # Giving an Agent its function (Programmer)


# def format_agent_task(agent_name: str, task: str) -> str:  # <-- (-> str) means the function has to send back a string via return
#     return f"The {agent_name} Agent is starting task: {task}."


# message = format_agent_task('Programmer', 'Programming')

# print(message)












# # Giving an Agent its function (Programmer)


# def format_agent_task(agent_name: str, task: str) -> None:  # <-- (-> None) means the function sends no value back via return
#     print(f"The {agent_name} Agent is starting task: {task}.")


# message = format_agent_task('Programmer', 'Programming')

# print(message)













# # Checking if the Agent is running by using Conditions and Booleans


# def can_run_agent(status: str) -> bool:

#     if status == 'Active':
#         return True
#     else:
#         return False


# agent_running = can_run_agent('Active')

# print(agent_running)
