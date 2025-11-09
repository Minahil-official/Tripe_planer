import os
import chainlit as cl
from dotenv import load_dotenv
from typing import Dict

# Load environment variables
load_dotenv()

@cl.on_chat_start
async def start():
    """
    Initializes the chat session and sets up any necessary components.
    """
    # Initialize session state
    cl.user_session.set("messages", [])
    
    # Send welcome message
    await cl.Message(
        content="Hello! I'm your trip planning assistant. How can I help you today?",
        author="Assistant"
    ).send()

@cl.on_message
async def main(message: cl.Message):
    """
    Main message handler for the chat interface.
    """
    # Get current messages
    messages = cl.user_session.get("messages")
    
    # Add user message to history
    messages.append({"role": "user", "content": message.content})
    
    # Here you can add your trip planning logic
    # For now, we'll just echo back a simple response
    response = f"I received your message about: {message.content}\nI'm currently in development, but soon I'll be able to help you plan your perfect trip!"
    
    # Add assistant response to history
    messages.append({"role": "assistant", "content": response})
    
    # Update session messages
    cl.user_session.set("messages", messages)
    
    # Send response
    await cl.Message(
        content=response,
        author="Assistant"
    ).send()

if __name__ == "__main__":
    # The application will be run by the Chainlit CLI
    pass 