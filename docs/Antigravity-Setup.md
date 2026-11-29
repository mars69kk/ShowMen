# Antigravity and environment readiness
## Host and workspace
Use a working SO-101 station first. Do not migrate or reinstall working drivers. Verify actual RUA release, OS compatibility, camera and robot connectivity. Current RUA docs describe Linux x86-64 glibc >=2.39 and macOS 14+ Apple Silicon; Windows via WSL2. Confirm on selected host.
```bash
git clone https://github.com/mars69kk/ShowMen.git
cd ShowMen
git status --short --branch
git log -1 --oneline
```
Use credential manager/GitHub CLI for authentication; never embed tokens. Public repo authorized for standalone competition material; do not import another team's application. Open checkout in Antigravity, review workspace trust and confirm AGENTS.md is loaded in Rules; explicitly read it if not. Ensure agent shell runs on intended OS. Start with the root ANTIGRAVITY-MASTER-PROMPT.md.
## Robotics plugin
Install/update from https://antigravity.google/. In Customizations / Build With Google select Robotics, or if documented CLI is installed and signed in:
```bash
agy plugin install https://github.com/google-deepmind/robotics-antigravity-plugin
```
Marketplace version bundles MuJoCo skills; direct installation may require separate MuJoCo skill setup (verify README). Use plugin for simulation/development, not as a replacement for RUA runtime. No autonomous hardware activation.
## Read-only checks (Linux/WSL)
```bash
uname -a
ldd --version | head -n 1
python3 --version
uv --version
git --version
command -v agy || true
lsusb
ls -l /dev/ttyUSB* /dev/ttyACM* /dev/video* 2>/dev/null || true
```
Inspect dependency manifests first; use project-local uv environment. RUA docs provide uv add hebbian-rua; verify version compatibility and actual installed APIs. Inspect uv run rua serve --help, not a real hardware server. WSL USB reference: https://learn.microsoft.com/windows/wsl/connect-usb. Serial passthrough does not prove camera support. No global driver changes or device attachment without operator approval.
## Credentials and probes
Verify separate application Gemini API access/quotas, not merely IDE login. Use approved secret store or GEMINI_API_KEY; check presence without printing. Probe Carbon and Hydrogen separately with harmless text, approved still image and structured response; record sanitized IDs/results. Single eligible Gemini fallback. Verify installed RUA imports and read-only station state under local permission. Verify calibration, camera freshness, exclusive control and named operator. Start simulator/mock first. Physical activation, calibration and motion require local authorization and operator supervision.
## Sign-off
Complete templates/Readiness.md. IDE readiness is not physical readiness. Begin P0 mock development without waiting for hardware. Report blockers, actual evidence and next gate; do not stop at a plan.
