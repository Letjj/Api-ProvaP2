
FROM node:18-slim

WORKDIR /usr/src/app

# 3. Copia os arquivos de configuração de dependências
COPY package*.json ./

# 4. Instala as dependências do Node.js (Express, Mongoose, etc.)
RUN npm install

# 5. Copia o resto dos arquivos do seu projeto para o container
COPY . .

# 6. Expõe a porta em que a API vai rodar
EXPOSE 3000

# 7. Comando para iniciar o servidor
CMD ["npm", "start"]