let userId = null

async function login(){
let username = document.getElementById("username").value
let password = document.getElementById("password").value

let res = await fetch("http://localhost:5000/login",{
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify({username,password})
})

let data = await res.json()

if(data.status=="ok"){
userId = data.user.id
alert("Login success")
}
}

async function addItem(){
let category=document.getElementById("category").value
let color=document.getElementById("color").value
let season=document.getElementById("season").value

await fetch("http://localhost:5000/wardrobe/add",{
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify({user_id:userId,category,color,season,style:"casual"})
})
}

async function generateOutfit(){
let res=await fetch("http://localhost:5000/generate",{
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify({user_id:userId})
})

let data=await res.json()
document.getElementById("result").innerText=JSON.stringify(data)
}