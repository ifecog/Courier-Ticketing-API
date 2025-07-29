FROM python:3.9.21-slim


WORKDIR /code


COPY ./requirements.txt /code/requirements.txt


RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt


COPY . /code

EXPOSE 9300
RUN chmod +x run.sh