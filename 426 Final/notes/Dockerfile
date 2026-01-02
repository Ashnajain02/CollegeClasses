FROM node:alpine

WORKDIR /Users/ashnajain/Desktop/Final/notes

COPY package*.json ./

RUN npm install express

COPY . .

EXPOSE 4002

CMD ["node", "index.js"]