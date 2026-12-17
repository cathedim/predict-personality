document.getElementById("form-predict").addEventListener("submit", function(e) {
  e.preventDefault();

  const data = new FormData();
  data.append('time_spent_alone', document.getElementById("time-spent-alone").value);
  data.append('stage_fear', document.getElementById("stage-fear").value);
  data.append('social_event_attendance', document.getElementById("social-event-attendance").value);
  data.append('going_outside', document.getElementById("going-outside").value);
  data.append('drained_after_socializing', document.getElementById("drained-after-socializing").value);
  data.append('friends_circle_size', document.getElementById("friends-circle-size").value);
  data.append('post_frequency', document.getElementById("post-frequency").value);
  
  predict_personality(data);
})

async function predict_personality(data) {    
  let url = `http://127.0.0.1:5000/predict_personality?${data}`;
  const resp = await fetch(url, {
    method: 'post',
    body: data
  })
    .then((response) => response.json())
    .catch((error) => {
      console.error('Error: ', error);
    });
    
    alert("You're an "+resp.personality+"!");
}