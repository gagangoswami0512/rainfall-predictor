#!/bin/bash

docker rm -f rainfall-app 2>/dev/null

docker run -d \
    -p 8501:8501 \
    --name rainfall-app \
    rainfall-prediction

sleep 3

cmd.exe /C start http://localhost:8501
