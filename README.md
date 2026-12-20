<p align="center">
  <img src="./musashi.svg" width="100%" alt="Animated ink triptych of Miyamoto Musashi in the wind. Accept what you can’t change. Change what you can’t accept. Try and you win or learn. Don’t try and you never know.">
</p>

<h2>About</h2>

<p>I’m a fourth-year student at the <strong>University of Wolverhampton</strong>. I write Python and TypeScript, and I’m interested in a career in <strong>cybersecurity</strong>, particularly <strong>penetration testing</strong>.</p>

<h3>API security · What belongs in a sign-in log?</h3>

<p>For a failed sign-in, this example logs only the server’s request ID and the status code. The password stays out of the log, as do any fields added later.</p>

<details>
<summary>View the Python example and test</summary>

```python
def log_fields(event):
    return {key: event[key] for key in ("request_id", "status")}


attempt = {
    "request_id": "req-42",
    "status": 401,
    "password": "demo-only",
    "new_field": "unexpected data",
}

assert log_fields(attempt) == {"request_id": "req-42", "status": 401}
```

</details>

<p><img src="./activity.svg" width="100%" alt="Public GitHub contributions and active days over the past year"></p>

<p align="center">
  <a href="https://t.me/wtf_azik"><img src="./telegram.svg" alt="Telegram" height="36"></a>
  <a href="https://www.linkedin.com/in/azizbek-y-502869298/"><img src="./linkedin.svg" alt="LinkedIn" height="36"></a>
  <a href="https://www.instagram.com/wtf_azik/"><img src="./instagram.svg" alt="Instagram" height="36"></a>
  <a href="https://www.tiktok.com/@wtf_azik"><img src="./tiktok.svg" alt="TikTok" height="36"></a>
  <a href="mailto:rixxavo@gmail.com"><img src="./email.svg" alt="Email" height="36"></a>
</p>

<p align="center">
  <a href="mailto:rixxavo@gmail.com">rixxavo@gmail.com</a> is for business enquiries only.<br>
  For urgent matters, message me on Telegram at <a href="https://t.me/wtf_azik">@wtf_azik</a>.
</p>
