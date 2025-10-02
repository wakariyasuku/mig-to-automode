import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import time

def main():
    st.title('🚀 EKS Streamlit Demo App')
    st.write('Welcome to our Kubernetes-powered Streamlit application!')
    
    # App info
    st.subheader('📊 Application Information')
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("Status", "Running", "✅")
        st.metric("Platform", "Amazon EKS")
    
    with col2:
        st.metric("Deployment Time", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        st.metric("Container Port", "8501")
    
    # Interactive features
    st.subheader('🎯 Interactive Demo')
    
    # Simple calculator
    st.write("**Simple Calculator**")
    num1 = st.number_input("Enter first number", value=0.0)
    num2 = st.number_input("Enter second number", value=0.0)
    operation = st.selectbox("Choose operation", ["+", "-", "×", "÷"])
    
    if st.button("Calculate"):
        if operation == "+":
            result = num1 + num2
        elif operation == "-":
            result = num1 - num2
        elif operation == "×":
            result = num1 * num2
        elif operation == "÷":
            result = num1 / num2 if num2 != 0 else "Error: Division by zero"
        
        st.success(f"Result: {result}")
    
    # Data visualization
    st.subheader('📈 Sample Data Visualization')
    
    if st.button("Generate Random Chart"):
        # Generate random data
        data = pd.DataFrame({
            'x': range(10),
            'y': np.random.randn(10).cumsum()
        })
        
        st.line_chart(data.set_index('x'))
        st.write("Random data generated successfully!")
    
    # Message board (in-memory)
    st.subheader('💬 Message Board')
    
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    
    message = st.text_input('Leave a message:')
    if st.button('Add Message') and message:
        st.session_state.messages.append({
            'message': message,
            'timestamp': datetime.now().strftime("%H:%M:%S")
        })
        st.success('Message added!')
    
    # Display messages
    if st.session_state.messages:
        st.write("**Recent Messages:**")
        for i, msg in enumerate(reversed(st.session_state.messages[-5:])):
            st.write(f"🔹 {msg['message']} _(at {msg['timestamp']})_")
    else:
        st.write("No messages yet. Be the first to leave one!")
    
    # System info
    st.subheader('🔧 System Information')
    st.write(f"**Current Time:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    st.write("**Framework:** Streamlit")
    st.write("**Deployment:** Kubernetes on Amazon EKS")
    st.write("**Load Balancer:** AWS Application Load Balancer")

if __name__ == '__main__':
    main()