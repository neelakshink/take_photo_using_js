<!-- save as capture-photo.html and open in a secure context (https or localhost) -->
<!doctype html>
<html>
<head><meta charset="utf-8"><title>Capture Photo</title></head>
<body>
  <h3>Webcam Photo Capture</h3>
  <video id="video" autoplay playsinline width="480" height="360" style="border:1px solid #ccc"></video>
  <br/>
  <button id="snap">Capture Photo</button>
  <canvas id="canvas" width="480" height="360" style="display:none;"></canvas>
  <div>
    <h4>Captured Image</h4>
    <img id="photo" alt="Captured photo will appear here" />
  </div>

  <script>
    const video = document.getElementById('video');
    const canvas = document.getElementById('canvas');
    const photo = document.getElementById('photo');
    const snapBtn = document.getElementById('snap');
    const ctx = canvas.getContext('2d');

    async function startCamera() {
      try {
        const stream = await navigator.mediaDevices.getUserMedia({ video: true, audio: false });
        video.srcObject = stream;
      } catch (err) {
        alert('Could not access camera: ' + err.message);
      }
    }

    snapBtn.addEventListener('click', () => {
      // draw current frame to canvas and convert to data URL
      ctx.drawImage(video, 0, 0, canvas.width, canvas.height);
      const dataUrl = canvas.toDataURL('image/png');
      photo.src = dataUrl; // display
      // dataUrl is ready to be uploaded or emailed
      console.log('Captured base64 length:', dataUrl.length);
    });

    startCamera();
  </script>
</body>
</html>
