// write a conditional statement to check if someone's favourite color is red if it is not mentioned that they are being a couch potato. Make sure to check if their favourite colour is black too.
// Make sure to check if the person,s fovourite colour is not undefined

//let person1 = prompt("What is your favourite color?");//index.html

//let person1 = "white"
//()parenthesis
//if(person1 == "red"){
  console.log("potato")
  console.log("Their favourite color is red");
//} else if(person1 == "black"){
  console.log("Their favourite colour is black");
//} else if(person1 == undefined){
  console.log("Haibo this person doesn't have a favourite colour");
//} else{
  console.log("You are a couch potato");
//}

//person1 = "white"

//switch (person1) {//key// cannot check for range of values person1 >= 12(won't work)
  //case "red":
    console.log("Their favourite colour is red")
    //break;
  //case "black":
    console.log("Their favourite colour is black")
  //case undefined:
    console.log("Haibo this person doesn't have a favourite colour")
  //default: //else
    //console.log("Your colour is " +person1);
    //break;
//}

//switch (true) {
  //case person1 = "red" && person1 != undefined || person1 == "green":
    console.log("Their favourite colour is red")
    //break;
  //case "black":
    console.log("Their favourite colour is black")
  //case undefined:
    console.log("Haibo this person doesn't have a favourite colour")
  //default: //else
    //console.log("Your colour is " +person1);
    //break;
//}

let person1 ="white" //index.html

console.log(person1=="red"?"Their colour is red":"it is not red");

let fruits = ["apple", "strawberry", "pear"]
//start//condition//increment//decrement
for (let m=0; m <fruits.length; m++) {
  console.log(fruits[m]);
}

//Create a for lopp that prints out the vegetables in a numbered order.

//let vegetables = ["lettue", "tomato", "avocado", "carrot"];
//for (let v = 0; v < vegetables.length; v++) {
  //console.log(vegetables[v]);
//}

//let vegetables = ["lettue", "tomato", "avocado", "carrot"];
//for (let v = 0; v < vegetables.length; v++) {
  //console.log(`${v+1}. ${vegetables[v]}`);
//} //use for a numbered list

//check if there is a carrot or avocado in your list

let vegetables = ["lettue", "tomato", "avocado", "carrot"];
for (let v = 0; v < vegetables.length; v++) {
  if(vegetables[v]==("carrot") || vegetables[v]==("avocado")) {
    console.log("There is a " +vegetables[v]+ " in the list");
  }
}

for (let k of vegetables) {
  console.log(k);
}