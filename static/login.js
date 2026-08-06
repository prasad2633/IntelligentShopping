async function login(){

    const username =
        document.getElementById("username").value;

    const password =
        document.getElementById("password").value;

    const response = await fetch("/login",{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({

            username,

            password

        })

    });

    const data = await response.json();

    if(data.session_id){

        sessionStorage.setItem(

            "session_id",

            data.session_id

        );

        sessionStorage.setItem(

            "username",

            data.username

        );

        window.location="/";

    }

    else{

        alert(data.message);

    }

}