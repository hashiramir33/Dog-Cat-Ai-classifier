async function predict() {
    let file = document.getElementById("image").files[0];

    if(!file){

        alert("select an image")
        return
    }
    let formData = new FormData();
    formData.append("image", file);

    let response = await fetch("/predict", {
    method: "POST",
    body: formData
    });


    let data = await response.json();

    if (!response.ok) {
    document.getElementById("result").innerText = data.error;
    return;
}




    document.getElementById("result").innerText = "The prediction is " + data.prediction;






    
}