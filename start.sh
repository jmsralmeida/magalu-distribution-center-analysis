#!/bin/bash

# Script de inicialização da aplicação Python com pyenv no WSL

echo "=== Inicializando aplicação Magalu Distribution Center Analysis ==="

# Configurar pyenv
export PYENV_ROOT="$HOME/.pyenv"
export PATH="$PYENV_ROOT/bin:$PATH"
eval "$(pyenv init -)"

# Ativar ambiente virtual
echo "Ativando ambiente virtual..."
source venv/bin/activate

# Executar aplicação
echo "Executando aplicação..."
python main.py
