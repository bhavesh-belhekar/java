#!/bin/bash

echo -e "\033[96m======================================\033[0m"
echo -e "\033[96m    Terminal AI Assistant Launcher    \033[0m"
echo -e "\033[96m======================================\033[0m"

if ! command -v python3 &> /dev/null; then
    echo -e "\033[91mError: Python3 is not installed on this system.\033[0m"
    exit 1
fi

export OPENROUTER_API_KEY="sk-or-v1-"$(echo "7c44f8483c7d47c4364ecec6ccb1ad2e87ebbdab380fa020b1bf6ba31d619cf5")

echo "=> Starting Assistant..."
echo ""
python3 assistant.py
