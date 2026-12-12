btn=document.getElementById("btn");
head=document.getElementById("head");
count=true;
btn.addEventListener("click",function(){
    
    if(count==true){
        box.innerHTML = `<h1>Welcome!"</h1>`;
        box.style.backgroundColor = "yellow";
        count=false
    }
    else{
        box.innerHTML = `<h1>Welcome! TO MR5JK5"</h1>`;
        box.style.backgroundColor = "RED";
        count=true
    }
    
})
