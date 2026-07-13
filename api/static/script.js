const input = document.getElementById("message");
const chatBox = document.getElementById("chat-box");

input.addEventListener("keypress", function(event){

    if(event.key==="Enter"){
        sendMessage();
    }

});

function addMessage(text,type){

    const row=document.createElement("div");

    row.className="message "+type;

    const bubble=document.createElement("div");

    bubble.className="bubble";

    bubble.innerText=text;

    row.appendChild(bubble);

    chatBox.appendChild(row);

    chatBox.scrollTop=chatBox.scrollHeight;

}

async function sendMessage(){

    const message=input.value.trim();

    if(message==="") return;

    addMessage(message,"user");

    input.value="";

    addMessage("Thinking...","ai");

    try{

        const response=await fetch("/chat",{

            method:"POST",

            headers:{
                "Content-Type":"application/json"
            },

            body:JSON.stringify({

                message:message

            })

        });

        const data=await response.json();

        chatBox.lastChild.remove();

        addMessage(data.reply,"ai");

    }

    catch(error){

        chatBox.lastChild.remove();

        addMessage("Server is offline.","ai");

        console.error(error);

    }

}