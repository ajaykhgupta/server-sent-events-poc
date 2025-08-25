# **POC on Server-Sent Events**

This is a simple **Proof of Concept (POC)** to demonstrate **Server-Sent Events (SSE)**, where the backend streams logs to the frontend in real-time using FastAPI and a lightweight UI built with HTML and JavaScript.

---

## **Backend**

For the backend, we are using **FastAPI** as the framework along with the `faker` library to generate mock log messages.

When a request hits the `/logs` endpoint, the server starts streaming log text to the client with an interval of **1 second**.

The key point in enabling **Server-Sent Events** streaming is setting the correct media type in the response:

```python
media_type="text/event-stream"
```

This ensures the response is **treated as a stream** by the browser.

---

### **Steps to Set Up the Backend**

1. Clone the repository:

   ```bash
   git clone <your_repo_url>
   cd <your_repo_folder>
   ```

2. Create a virtual environment and activate it:

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. Install the requirements:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the FastAPI server:

   ```bash
   uvicorn main:app --reload
   ```

---

## **Frontend (UI)**

The frontend is a simple HTML file with JavaScript that connects to the `/logs` endpoint using **EventSource**.
Each new message streamed by the backend is appended to the UI in real time.

For reference, you can learn more about SSE on MDN:
[MDN - Using Server-Sent Events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events)

---

### **Steps to View the UI**

1. Open the `index.html` file in your browser:

   ```
   http://127.0.0.1:8000/
   ```

2. You will see the logs appearing live on the screen as they are streamed from the backend.

---

## **How to Use**

1. Clone the repository.
2. Set up and activate the virtual environment.
3. Install backend dependencies.
4. Start the backend server using **uvicorn**.
5. Open the browser at `http://127.0.0.1:8000/` to see real-time logs streamed directly onto the UI.

---

## **Full Disclosure**

This README was rewritten with assistance from an LLM based on the pointers I provided to save time and improve clarity.
