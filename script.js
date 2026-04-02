const API = "https://bk1nl0ev93.execute-api.us-east-1.amazonaws.com/default/banking-api"

let currentAccount = ""

async function createAccount(){

let name = document.getElementById("name").value
let initial = parseFloat(document.getElementById("initial").value)

let res = await fetch(API+"/create-account",{
method:"POST",
headers:{'Content-Type':'application/json'},
body:JSON.stringify({name:name,initial_balance:initial})
})

let data = await res.json()

currentAccount = data.account_id

alert("Account Created\nID: "+data.account_id)

getBalance()
}

async function deposit(){

let id=document.getElementById("deposit_id").value
let amount=parseFloat(document.getElementById("deposit_amount").value)

await fetch(API+"/deposit",{
method:"POST",
headers:{'Content-Type':'application/json'},
body:JSON.stringify({account_id:id,amount:amount})
})

getBalance()
}

async function withdraw(){

let id=document.getElementById("withdraw_id").value
let amount=parseFloat(document.getElementById("withdraw_amount").value)

await fetch(API+"/withdraw",{
method:"POST",
headers:{'Content-Type':'application/json'},
body:JSON.stringify({account_id:id,amount:amount})
})

getBalance()
}

async function transfer(){

let from=document.getElementById("from").value
let to=document.getElementById("to").value
let amount=parseFloat(document.getElementById("transfer_amount").value)

await fetch(API+"/transfer",{
method:"POST",
headers:{'Content-Type':'application/json'},
body:JSON.stringify({from_account:from,to_account:to,amount:amount})
})

getBalance()
}

async function getBalance(){

if(currentAccount=="") return

let res=await fetch(API+"/balance/"+currentAccount)

let data=await res.json()

document.getElementById("balance").innerText="$"+data.balance
}
