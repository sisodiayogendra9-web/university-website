

// function greet() {
//     const name = prompt("Enter your name:");
//     alert("Hello, " + name + "! Welcome to my website.");
//   }
//   greet();


//   {
//     let password
//     do{
//       password = prompt(` Enter Name PassCode? `)
//       ;

//     }while(password !== " Anish Jain");
//   }

 // javaScript for Toggle menu


 let navLink = document.getElementById("navLinks")

 function showMenu() {
         navLink.style.right = "0px";
     }
 function hideMenu() {
         navLink.style.right = "-200px";
     }




const text = document.querySelector(".hading")

let colorEdit = document.querySelector(".hading")

colorEdit.style.color ="yellow";

const load =()=>{
    setTimeout(()=>{
        text.textContent = "Welcome To ";
    },0);
    setTimeout(()=>{
        text.textContent = " Our University";
    },2000);
    setTimeout(()=>{
        text.textContent = " Welcome To Our University";
    },4000);
}

load();
setInterval(load,8000);