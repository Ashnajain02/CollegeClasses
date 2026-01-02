FROM node:alpine

WORKDIR /Users/ashnajain/Desktop/Final/appointments

COPY package*.json ./

RUN npm install express

COPY . .

EXPOSE 4000

CMD ["node", "index.js"]