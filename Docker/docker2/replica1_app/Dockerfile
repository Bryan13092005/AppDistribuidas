FROM python:latest
COPY . .
EXPOSE 5000
RUN pip install flask 
RUN pip install mysql-connector-python

CMD [ "python","app2.py" ]