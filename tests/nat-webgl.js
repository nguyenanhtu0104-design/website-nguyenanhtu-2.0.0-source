// Chạy trong console trên trang sa bàn độc lập đã tải xong. Không nạp vào website.
// Đếm các khung requestAnimationFrame có lệnh vẽ WebGL2 trong ba giây xoay.
// Giữ tab hiển thị. Đo trong trình duyệt, không đo tốc độ quét thực của màn hình.
(async () => {
  const scene = window.__blanca;
  const canvas = document.getElementById('gl');
  const ctx = canvas?.getContext('webgl2');
  if (!ctx || !scene || ctx.isContextLost()) throw Error('Sa bàn chưa sẵn sàng');
  const tick = () => new Promise(resolve => requestAnimationFrame(resolve));
  const startYaw = scene.C.yaw;
  const methods = ['drawArrays', 'drawElements', 'drawArraysInstanced', 'drawElementsInstanced'];
  const old = new Map();
  let rendered = false, frames = 0, elapsed = 0;
  const width = canvas.width;
  let minWidth = width;
  try {
    for (const name of methods) {
      const original = ctx[name];
      old.set(name, Object.getOwnPropertyDescriptor(ctx, name));
      ctx[name] = function (...args) {
        rendered = true;
        return original.apply(this, args);
      };
    }
    const start = await tick();
    while (elapsed < 3000) {
      if (document.hidden || ctx.isContextLost()) throw Error('Tab ẩn hoặc mất WebGL2');
      rendered = false;
      scene.fly({yaw: scene.C.yaw + 0.02}, true);
      elapsed = (await tick()) - start;
      if (rendered) frames++;
      minWidth = Math.min(minWidth, canvas.width);
    }
  } finally {
    for (const [name, descriptor] of old) {
      if (descriptor) Object.defineProperty(ctx, name, descriptor);
      else delete ctx[name];
    }
    scene.fly({yaw:startYaw}, true);
  }
  await new Promise(resolve => setTimeout(resolve, 750));
  const error = ctx.getError();
  if (!frames || error) throw Error('Không có khung hình hoặc lỗi WebGL ' + error);
  return {path: location.pathname, frames, ms:Math.round(elapsed),
    fps:Math.round(10000 * frames / elapsed) / 10, width, minWidth, restoredWidth:canvas.width};
})()
