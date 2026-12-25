#!/bin/zsh
cd "${0:A:h}"
echo 'Pressione Enter para usar neste Mac ou informe o IP deste Mac em uma rede privada de confiança.'
read ip
python3 remoto.py "${ip:-127.0.0.1}"
