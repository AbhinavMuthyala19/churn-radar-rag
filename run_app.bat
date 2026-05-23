@echo off
echo ======================================
echo Setting up Churn Radar AI...
echo ======================================

echo Creating virtual environment...
python -m venv venv

echo Activating environment...
call venv\Scripts\activate

echo Upgrading pip...
python -m pip install --upgrade pip

echo Installing ALL dependencies...
pip install streamlit
pip install python-dotenv
pip install langchain
pip install langchain-community
pip install langchain-core
pip install langchain-openai
pip install langchain-text-splitters
pip install faiss-cpu
pip install pydantic
pip install openai
pip install tiktoken

echo ======================================
echo Starting application...
echo ======================================

python -m streamlit run app/ui/main.py

pause