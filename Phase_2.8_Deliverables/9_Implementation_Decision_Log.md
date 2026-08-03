# Implementation Decision Log
- Decision: Utilize native browser `SpeechRecognition` instead of a third-party websocket for voice, minimizing payload and reducing external dependencies.
- Decision: Implement a dual-route structure in the JS `handlePromptSubmission` function to seamlessly pivot between auth and guest endpoints.