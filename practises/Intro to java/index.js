console.log("Hello there")

//const name = "Cial" //integer
let number1 = 15 // number
let bool = true // or false
let random // undefined
let zero = null // nothing

let fruits = ["apple", 12, "pear", 16, "strawberry", true, false, undefined]

// object
let person= {
  // property or key:value
  name: "Cial",
  age: 20,
  hairType: "Curly"
}

//destructuring - variable name MUST have the SAME name as the key/property
let {hairType,name,age} = person
console.log(hairType);
console.log("My name is "+name+" age "+age+" and I have "+hairType+" hair")

console.log(person.name) // dot notation
console.log(person["name"]) // bracket notation
console.log(number1)
console.log(name)
console.log(fruits[0])

// template literals
console.log(`My name is ${name} age ${age} and I have ${hairType} hair`)

//let x = 10
//console.log(x);
//console.log(x++); // post increment
//console.log(x--); // post decrement
//console.log(++x); //pre increment
//console.log(--x); // pre decrement

let x = 10
let y = 20
console.log(x > y);
console.log(name == "Cial"); // case sensitive
