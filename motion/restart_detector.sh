#!/bin/bash

pkill -f detector.py
cd /opt/nvr-dashboard/motion
exec ./venv/bin/python detector.py
