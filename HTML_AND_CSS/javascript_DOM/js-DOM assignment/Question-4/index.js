input=document.getElementById("input");
count=document.getElementById("count");

// input.addEventListener=("input",function() {
input.addEventListener("input", function() {
    length1=input.value.length
    count.innerHTML=length1
    if (length1>40){
        count.style.color="red";
    }else{
        count.style.color="black"
    }
})