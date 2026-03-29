FROM python:latest
WORKDIR /home
COPY app.py /home
COPY requirements.txt /home
RUN  pip install -r requirements.txt
EXPOSE 5000
CMD python app.py
