FROM python:latest
WORKDIR /app
RUN pip install flask
COPY servidor.py /app/
EXPOSE 5000
CMD [ "python","servidor.py" ]