from src.langgraphagenticai.state.state import State


class BasicChatbotNode:
    """
    Basic Chatbot implementation
    """

    def __init__(self, model):
        self.llm = model

    def process(self, state: State) -> dict:
        response = self.llm.invoke(state["messages"])

        return {
            "messages": [response]
        }