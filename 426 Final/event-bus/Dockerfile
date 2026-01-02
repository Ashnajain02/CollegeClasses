FROM node:alpine

WORKDIR /Users/ashnajain/Desktop/Final/event-bus

COPY package*.json ./

RUN npm install express

COPY . .

EXPOSE 8000

CMD ["node", "index.js"]