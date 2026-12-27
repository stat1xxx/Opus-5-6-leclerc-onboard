import sys, subprocess, numpy as np, cv2
W, H = 1350, 1080
lut = np.arange(256, dtype=np.uint8)
for h in range(58, 84): lut[h] = 97 + (h - 72) // 6
def rec(f):
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); hh, s, v = cv2.split(hsv)
    m = (s > 50) & (hh >= 58) & (hh <= 83)
    h2 = np.where(m, cv2.LUT(hh, lut), hh).astype(np.uint8)
    s2 = np.where(m, np.minimum(255, (s.astype(np.uint16) * 11) // 10), s).astype(np.uint8)
    return cv2.cvtColor(cv2.merge([h2, s2, v]), cv2.COLOR_HSV2BGR)
if sys.argv[1] == 'test':
    for n in sys.argv[2:]: cv2.imwrite('r_' + n.replace('.png', '.jpg'), rec(cv2.imread(n)))
else:
    rd = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', sys.argv[2] if len(sys.argv) > 2 else 'in.mp4', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '25', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', 'v.mp4'], stdin=subprocess.PIPE)
    n = W * H * 3
    while True:
        b = rd.stdout.read(n)
        if len(b) < n: break
        wr.stdin.write(rec(np.frombuffer(b, np.uint8).reshape(H, W, 3)).tobytes())
    wr.stdin.close(); wr.wait()
