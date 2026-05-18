#Base Image
FROM python:3.12-slim

#Working directory
WORKDIR /app

#COPY requirements.txt
COPY requirements.txt .

#Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

#COPY project files
COPY . .

#Expose flask port
EXPOSE 5000

#RUN FLASK APP
CMD ["python","app.py"]