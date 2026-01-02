
let alphabet = "abcdefghijklmnopqrstuvwxyz"

export function caesarEncrypt(message, shift){
    let encrypted = ""
    for (let i = 0; i < message.length; i++){
        let letter = message[i]
        let indexX = alphabet.indexOf(letter)
        let newIndex = indexX + shift
        if (newIndex >= 26){
            newIndex = newIndex - 26
        }
        letter = alphabet[newIndex]
        encrypted += letter
    }
    return encrypted
}

export function caesarDecrypt(message, shift){
    let decrypted = ""
    for (let i = 0; i < message.length; i++){
        let letter = message[i]
        let indexX = alphabet.indexOf(letter)
        let newIndex = indexX - shift
        if (newIndex < 0){
            newIndex = newIndex + 26
        }
        letter = alphabet[newIndex]
        decrypted += letter
    }
    return decrypted
}

let input = "bcda"
console.log("Testing Decryption w/ Shift 1")
console.log("Input Message: ", input)
console.log("Output Message:", caesarDecrypt(input, 1))

//caesarDecrypt("bcda", 1)