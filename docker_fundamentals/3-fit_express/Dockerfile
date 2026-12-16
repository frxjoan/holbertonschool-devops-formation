FROM node:20-alpine

WORKDIR /usr/src/app

COPY index.js .
COPY package.json .


COPY . .
EXPOSE 3000
RUN npm install

CMD ["node", "index.js"]
