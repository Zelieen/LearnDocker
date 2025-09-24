FROM debian:stable-slim

# copy code and data
COPY main.py main.py
COPY books/ books/

# install python 3 interpreter
RUN ["apt", "update"]
RUN ["apt", "install", "-y", "python3"]

# run the bookbot
CMD ["python3", "main.py"]