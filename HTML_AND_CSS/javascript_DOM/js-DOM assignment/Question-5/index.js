let form = document.getElementById("form");
let name = document.getElementById("name");
let btn = document.getElementById("btn");
let msg = document.getElementById("msg");

form.addEventListener("submit",function(e){
    e.preventDefault();
    msg.innerHTML=`thankyou ${name.value} !`;
    name.value="";
})