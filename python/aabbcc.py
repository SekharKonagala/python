# Login.jsx
import React, { useState } from "react";
import axios from "axios";
import "./Login.css";
export default function Login() {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");

  const handleLogin = async (e) => {
    e.preventDefault();
    try {
      const response = await axios.post("http://localhost:8000/login/", {
        username,
        password,
      });
      alert(response.data.message); // Success
    } catch (err) {
      setError("Invalid username or password");
    }
  };

 return (
  <div className="login-page">
    <div className="login-container">
      <h2>Bank Login</h2>
      <form onSubmit={handleLogin}>
        <input
          type="text"
          placeholder="Username"
          value={username}
          onChange={(e) => setUsername(e.target.value)}
          required
        />
        <input
          type="password"
          placeholder="Password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          required
        />
        <button type="submit">Login</button>
        {error && <p className="error">{error}</p>}
      </form>
    </div>
  </div>
);
}


# Login.css
*{
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}
.login-page {
  background-image: url('../assets/bank_bg.jpg');
  background-size: cover;
  background-position: center;
  background-attachment: fixed; /* This makes it fixed */
  height: 100vh;
  width: 100vw;
  display: flex;
  justify-content: center;
  align-items: center;
}


.login-container {
  width: 300px;
  margin: auto;
  padding: 20px;
  background:yellowgreen;
  border-radius: 8px;
}
input {
  width: 100%;
  margin: 10px 0;
  padding: 8px;
  color:white;
}
input::placeholder {
  color: lightgray;
}
button {
  width: 100%;
  padding: 10px;
  background-color: #007bff;
  color: white;
  border: none;
}
.error {
  color: red;
}

# App.jsx
# import { useState } from 'react'
import reactLogo from './assets/react.svg'
import viteLogo from '/vite.svg'
import './App.css'

/*function App() {
  const [count, setCount] = useState(0)

  return (
    <>
      <div>
        <a href="https://vite.dev" target="_blank">
          <img src={viteLogo} className="logo" alt="Vite logo" />
        </a>
        <a href="https://react.dev" target="_blank">
          <img src={reactLogo} className="logo react" alt="React logo" />
        </a>
      </div>
      <h1>Vite + React</h1>
      <div className="card">
        <button onClick={() => setCount((count) => count + 1)}>
          count is {count}
        </button>
        <p>
          Edit <code>src/App.jsx</code> and save to test HMR
        </p>
      </div>
      <p className="read-the-docs">
        Click on the Vite and React logos to learn more
      </p>
    </>
  )
}

export default App*/
import Login from "./components/Login";

function App() {
  return (
    <div>
      <Login />
    </div>
  );
}

export default App;








Here’s a clean Django REST Framework backend for that login functionality (api/login/).

✅ Step 1 — In views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token

class LoginView(APIView):
    def post(self, request):
        email = request.data.get("email")
        password = request.data.get("password")

        if not email or not password:
            return Response({"error": "Email & password required"}, status=status.HTTP_400_BAD_REQUEST)

        user = authenticate(username=email, password=password)  # IF YOU USE email AS username

        if user is None:
            return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)

        token, _ = Token.objects.get_or_create(user=user)

        return Response({
            "message": "Login successful",
            "token": token.key
        }, status=status.HTTP_200_OK)


✅ Step 2 — In urls.py
from django.urls import path
from .views import LoginView

urlpatterns = [
    path('api/login/', LoginView.as_view(), name='login'),
]


✅ Step 3 — Make Sure These Are Enabled in settings.py
INSTALLED_APPS = [
    'rest_framework',
    'rest_framework.authtoken',
    ...
]

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
    ]
}


✅ If You Created User With username Instead of email
Change this line:
user = authenticate(username=email, password=password)

to:
from django.contrib.auth.models import User

try:
    user_obj = User.objects.get(email=email)
    user = authenticate(username=user_obj.username, password=password)
except User.DoesNotExist:
    return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)


Let me know — do you want register API too or JWT token instead of token auth?




# PROJECT
# BOOK MY ORDER
🧾 How to Mention in Resume (Project Section)
Project: Online Food Ordering System
Duration: [e.g., 3 Months]
Technology Used: Python, Django, HTML, CSS, JavaScript, MySQL
Description:
Developed a web-based application that allows users to browse food items, place online orders, and track delivery status. Implemented modules for user registration, order management, and admin control.
Key Features:


User authentication and food ordering cart


Admin panel for managing menu items and orders


Real-time order tracking system


Database integration using MySQL


Role: Designed frontend pages and implemented backend logic using Django framework.

✅ Short Version (for one-line entry under Projects section)
Online Food Ordering System – A Django-based web application that enables users to order food online, with admin and order management modules. (Python, Django, MySQL)

Would you like me to make a complete resume project section for multiple projects (like Food Ordering + Book by Order + one more mini project)? I can format it like a professional resume.





# BANK DOCUMENT
Bank Management System (Python Full Stack)
Duration: [e.g., 3 Months]
Technologies: Python, Django, HTML, CSS, JavaScript, MySQL
Description:
Developed a full-stack web-based banking system that allows users to manage accounts, perform deposits, withdrawals, and transfers. Implemented authentication, admin dashboard, and database management for secure operations.
Key Features:


User authentication and account management


Admin control for monitoring users and transactions


CRUD operations using Django ORM and MySQL


Responsive frontend with HTML, CSS, and Bootstrap


Role: Designed and implemented both frontend and backend; integrated MySQL database for data storage and transactions.

Would you like me to generate this documentation as a downloadable Word (.docx) or PDF file formatted neatly for submission?





















