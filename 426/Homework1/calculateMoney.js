//Add a $1 processing fee when adding a new session
export function addProcessingFee(session){
    session.price += 1
    return session
}

export function calculateTotal(tutorName, sessions) {
  const totalAmount = sessions.reduce((accumulator, session) => {
    if (session.tutor === tutorName) {
      accumulator += session.price;
    }
    return accumulator;
  }, 0); 
  return totalAmount;
}

// let sessions = [
//     {
//       "id": 1,
//       "tutor": "Ashna Jain",
//       "price": 30
//     },
//     {
//         "id": 2,
//         "tutor": "Ashna Jain",
//         "price": 30
//       },
//       {
//         "id": 3,
//         "tutor": "Kopal Jain",
//         "price": 50
//       }
//     ]

// console.log(calculateTotal("Ashna Jain", sessions))


