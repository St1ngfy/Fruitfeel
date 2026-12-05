"""Single-flight secondary vision using an HTTP image prompt API."""

import base64
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import Request, urlopen


class SemanticWorker:
    def __init__(self, endpoint, model):
        self.endpoint = endpoint
        self.model = model
        self.executor = ThreadPoolExecutor(max_workers=1)
        self.future = None
        self.event = None

    @property
    def busy(self):
        return self.future is not None

    def capture(self, camera, event):
        # Webots device calls stay on the controller thread.
        with TemporaryDirectory(prefix="fly-navigator-") as directory:
            path = Path(directory) / "event.jpg"
            if camera.saveImage(str(path), 85) != 0:
                raise RuntimeError("Secondary camera could not save the event frame")
            image = path.read_bytes()
        self.event = event
        self.future = self.executor.submit(self._describe, image)

    def _describe(self, image):
        prompt = (
            "Describe the most relevant visible obstacle near the center in one short "
            "sentence. If it is unclear, say so. Do not give navigation instructions."
        )
        encoded = base64.b64encode(image).decode("ascii")
        chat_api = self.endpoint.rstrip("/").endswith("/chat/completions")
        if chat_api:
            payload = {
                "model": self.model,
                "stream": False,
                "max_tokens": 72,
                "temperature": 0,
                "messages": [
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt},
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{encoded}"
                                },
                            },
                        ],
                    }
                ],
            }
        else:
            payload = {
                "model": self.model,
                "stream": False,
                "prompt": prompt,
                "images": [encoded],
                "options": {"num_predict": 72, "temperature": 0},
            }
        request = Request(
            self.endpoint,
            data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json"},
        )
        with urlopen(request, timeout=20) as response:
            result = json.load(response)
        if chat_api:
            return result["choices"][0]["message"]["content"].strip()
        return result["response"].strip()

    def poll(self, wait=False):
        if not self.busy or (not wait and not self.future.done()):
            return None
        result = dict(self.event)
        try:
            result["description"] = self.future.result()
        except (OSError, ValueError, TypeError, LookupError, AttributeError) as error:
            result["error"] = str(error)
        self.future = None
        self.event = None
        return result

    def close(self):
        self.executor.shutdown(cancel_futures=True)
