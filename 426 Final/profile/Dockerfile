FROM node:alpine

WORKDIR /Users/ashnajain/Desktop/Final/profile

COPY package*.json ./

RUN npm install express

COPY . .

EXPOSE 4001

CMD ["node", "index.js"]