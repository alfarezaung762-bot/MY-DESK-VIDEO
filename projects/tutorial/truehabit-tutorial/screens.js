import { canvasTex, roundRect, drawImageContain, drawImageCover } from "./lib.js";

const SW = 540;
const SH = 1140;
const FH = 'Fredoka, "Segoe UI", sans-serif';
const FB = 'Nunito, "Segoe UI", sans-serif';

function orangeBtnGrad(ctx, x, y, w, h) {
  const g = ctx.createLinearGradient(x, y, x, y + h);
  g.addColorStop(0, "#FFA726");
  g.addColorStop(1, "#F57C00");
  return g;
}

function drawStatusBar(ctx, dark = false) {
  ctx.fillStyle = dark ? "#ffffff" : "#222222";
  ctx.font = `700 20px ${FB}`;
  ctx.textAlign = "left";
  ctx.textBaseline = "middle";
  ctx.fillText("09:41", 34, 34);
  roundRect(ctx, SW - 76, 25, 36, 18, 5);
  ctx.fillStyle = dark ? "rgba(255,255,255,0.85)" : "#222222";
  ctx.fill();
  // punch hole camera dot
  ctx.beginPath();
  ctx.arc(SW / 2, 34, 8.5, 0, Math.PI * 2);
  ctx.fillStyle = "#111";
  ctx.fill();
}

function drawHeader(ctx, { showWarning = true } = {}) {
  const hGrad = ctx.createLinearGradient(0, 0, 0, 190);
  hGrad.addColorStop(0, "#FFF9E6");
  hGrad.addColorStop(1, "#FFF2D2");
  ctx.fillStyle = hGrad;
  ctx.fillRect(0, 0, SW, 206);
  drawStatusBar(ctx, false);

  // Hamburger
  ctx.fillStyle = "#3E3A36";
  for (let i = 0; i < 3; i++) {
    roundRect(ctx, 32, 88 + i * 11, 30, 4.5, 2);
    ctx.fill();
  }

  // Title Habitmu
  ctx.fillStyle = "#2E2A26";
  ctx.font = `700 32px ${FH}`;
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  ctx.fillText("Habitmu", SW / 2 - (showWarning ? 14 : 0), 102);

  // Red warning badge
  if (showWarning) {
    ctx.fillStyle = "#EF5350";
    ctx.beginPath();
    ctx.arc(SW - 170, 102, 20, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#FFFFFF";
    ctx.font = `800 24px ${FH}`;
    ctx.textAlign = "center";
    ctx.fillText("!", SW - 170, 103);
  }

  // White [shield BLOKIR] pill
  roundRect(ctx, SW - 136, 79, 106, 46, 23);
  ctx.fillStyle = "#FFFFFF";
  ctx.fill();
  ctx.lineWidth = 2.8;
  ctx.strokeStyle = "#FFA726";
  ctx.stroke();
  ctx.fillStyle = "#E67700";
  ctx.font = `700 17.5px ${FH}`;
  ctx.textAlign = "center";
  ctx.fillText("BLOKIR", SW - 83, 103);
}

function drawStatusCard(ctx, y, pct = 0, done = 0, total = 4, reset = "08:40:21") {
  ctx.save();
  ctx.shadowColor = "rgba(180,120,40,0.12)";
  ctx.shadowBlur = 22;
  ctx.shadowOffsetY = 8;
  roundRect(ctx, 28, y, SW - 56, 134, 28);
  ctx.fillStyle = "#FFFFFF";
  ctx.fill();
  ctx.restore();

  const cx = 96, cy = y + 67, r = 40;
  ctx.lineWidth = 9;
  ctx.strokeStyle = "#F0F1F4";
  ctx.beginPath();
  ctx.arc(cx, cy, r, 0, Math.PI * 2);
  ctx.stroke();
  if (pct > 0) {
    ctx.strokeStyle = pct >= 100 ? "#66BB6A" : "#FF9800";
    ctx.lineCap = "round";
    ctx.beginPath();
    ctx.arc(cx, cy, r, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * (pct / 100));
    ctx.stroke();
  }
  ctx.fillStyle = "#2E2E38";
  ctx.font = `700 22px ${FH}`;
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  ctx.fillText(`${pct}%`, cx, cy);

  ctx.textAlign = "left";
  ctx.fillStyle = "#8C93A0";
  ctx.font = `700 16.5px ${FB}`;
  ctx.fillText("Status Tugas", 160, y + 36);
  ctx.fillStyle = "#262320";
  ctx.font = `700 25px ${FH}`;
  ctx.fillText(`${done} dari ${total} Selesai`, 160, y + 68);
  ctx.fillStyle = "#E67700";
  ctx.font = `800 16.5px ${FB}`;
  ctx.fillText(`Reset: ${reset}`, 160, y + 100);
}

function drawActionIcons(ctx, rx, cy, done = false) {
  if (!done) {
    // Orange play circle
    ctx.fillStyle = "#FF9800";
    ctx.beginPath();
    ctx.arc(rx - 68, cy, 15, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#FFFFFF";
    ctx.beginPath();
    ctx.moveTo(rx - 72, cy - 6);
    ctx.lineTo(rx - 61, cy);
    ctx.lineTo(rx - 72, cy + 6);
    ctx.closePath();
    ctx.fill();
  }
  // Orange pencil icon
  ctx.strokeStyle = "#FF9800";
  ctx.lineWidth = 2.6;
  ctx.lineCap = "round";
  ctx.beginPath();
  ctx.moveTo(rx - 40, cy + 8);
  ctx.lineTo(rx - 26, cy - 6);
  ctx.stroke();
  ctx.fillStyle = "#FF9800";
  ctx.beginPath();
  ctx.arc(rx - 24, cy - 8, 2.2, 0, Math.PI * 2);
  ctx.fill();
  // Red trash icon
  ctx.strokeStyle = "#EF5350";
  ctx.lineWidth = 2.4;
  ctx.strokeRect(rx - 8, cy - 6, 14, 15);
  ctx.beginPath();
  ctx.moveTo(rx - 11, cy - 7);
  ctx.lineTo(rx + 9, cy - 7);
  ctx.stroke();
}

function drawTaskCard(ctx, y, {
  title,
  meta,
  color = "#FFA726",
  done = false,
  activeBadge = null,
  activeColor = "#FF8F00",
  bg = "#FFFFFF",
} = {}) {
  const h = activeBadge ? 136 : 98;
  ctx.save();
  ctx.shadowColor = activeBadge ? "rgba(255,143,0,0.22)" : "rgba(0,0,0,0.06)";
  ctx.shadowBlur = activeBadge ? 18 : 12;
  ctx.shadowOffsetY = 5;
  roundRect(ctx, 26, y, SW - 52, h, 22);
  ctx.fillStyle = bg;
  ctx.fill();
  if (activeBadge) {
    ctx.lineWidth = 3;
    ctx.strokeStyle = activeColor;
    ctx.stroke();
  }
  ctx.restore();

  // Left priority bar
  ctx.save();
  roundRect(ctx, 26, y, SW - 52, h, 22);
  ctx.clip();
  ctx.fillStyle = done ? "#D0D4DC" : (activeBadge ? activeColor : color);
  ctx.fillRect(26, y, 10, h);
  ctx.restore();

  // Checkbox
  const cbx = 54, cby = y + h / 2 - 17;
  roundRect(ctx, cbx, cby, 34, 34, 9);
  if (done) {
    ctx.fillStyle = "#66BB6A";
    ctx.fill();
    ctx.strokeStyle = "#fff";
    ctx.lineWidth = 4.5;
    ctx.lineCap = "round";
    ctx.lineJoin = "round";
    ctx.beginPath();
    ctx.moveTo(cbx + 8, cby + 18);
    ctx.lineTo(cbx + 15, cby + 25);
    ctx.lineTo(cbx + 26, cby + 11);
    ctx.stroke();
  } else {
    ctx.lineWidth = 2.6;
    ctx.strokeStyle = "#CBD2D9";
    ctx.stroke();
  }

  let ty = y + (activeBadge ? 62 : 35);
  if (activeBadge) {
    roundRect(ctx, 106, y + 16, 198, 28, 14);
    ctx.fillStyle = "rgba(255,143,0,0.16)";
    ctx.fill();
    ctx.lineWidth = 1.8;
    ctx.strokeStyle = activeColor;
    ctx.stroke();
    ctx.fillStyle = activeColor;
    ctx.font = `700 13.5px ${FH}`;
    ctx.textAlign = "left";
    ctx.textBaseline = "middle";
    ctx.fillText(activeBadge, 120, y + 30);
  }

  ctx.textAlign = "left";
  ctx.textBaseline = "middle";
  ctx.fillStyle = done ? "#9AA2B1" : "#262320";
  ctx.font = `700 20.5px ${FB}`;
  ctx.fillText(title, 106, ty);
  if (done) {
    const tw = ctx.measureText(title).width;
    ctx.strokeStyle = "#9AA2B1";
    ctx.lineWidth = 2.2;
    ctx.beginPath();
    ctx.moveTo(106, ty);
    ctx.lineTo(106 + tw, ty);
    ctx.stroke();
  }
  ctx.fillStyle = "#8C93A0";
  ctx.font = `700 14.5px ${FB}`;
  ctx.fillText(meta, 106, ty + 28);

  drawActionIcons(ctx, SW - 50, y + h / 2, done);
}

function drawBottomFabRow(ctx, highlightHelp = false) {
  if (highlightHelp) {
    ctx.fillStyle = "rgba(255,167,38,0.28)";
    ctx.beginPath();
    ctx.arc(68, SH - 88, 54, 0, Math.PI * 2);
    ctx.fill();
  }
  ctx.save();
  ctx.shadowColor = "rgba(0,0,0,0.10)";
  ctx.shadowBlur = 12;
  ctx.beginPath();
  ctx.arc(68, SH - 88, 34, 0, Math.PI * 2);
  ctx.fillStyle = "#FFFFFF";
  ctx.fill();
  ctx.lineWidth = 2.6;
  ctx.strokeStyle = highlightHelp ? "#FFA726" : "#E0E4EA";
  ctx.stroke();
  ctx.restore();
  ctx.fillStyle = highlightHelp ? "#E67700" : "#334155";
  ctx.font = `700 30px ${FH}`;
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  ctx.fillText("?", 68, SH - 87);

  ctx.save();
  ctx.shadowColor = "rgba(245,124,0,0.42)";
  ctx.shadowBlur = 18;
  ctx.shadowOffsetY = 8;
  roundRect(ctx, SW - 252, SH - 120, 218, 66, 33);
  ctx.fillStyle = orangeBtnGrad(ctx, SW - 252, SH - 120, 218, 66);
  ctx.fill();
  ctx.restore();
  ctx.fillStyle = "#FFFFFF";
  ctx.font = `700 24px ${FH}`;
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  ctx.fillText("+ Tugas Baru", SW - 143, SH - 87);
}

function drawRealScreen(ctx, img, { topBarBg = "#FFF8E1", darkStatus = false, cropTopPct = 0.042, cropBotPct = 0.058 } = {}) {
  ctx.fillStyle = topBarBg;
  ctx.fillRect(0, 0, SW, SH);
  if (img) {
    const sy = Math.round(img.height * cropTopPct);
    const sh = Math.round(img.height * (1 - cropTopPct - cropBotPct));
    ctx.drawImage(img, 0, sy, img.width, sh, 0, 50, SW, SH - 50);
  }
  drawStatusBar(ctx, darkStatus);
}

export function buildAllScreens({ mascot, char1, char8, badge30, badge14, badge7, badgeBronze, logo, real = {} }) {
  const s = {};
  const heroChar = char8 || char1 || mascot;
  const altChar = char1 || mascot;

  // === REAL TRUEHABIT SCREENSHOTS (100% authentic Light Mode!) ===
  s.realHomeWarn     = canvasTex(SW, SH, (ctx) => drawRealScreen(ctx, real.homeWarn, { topBarBg: "#FFF8E1" }));
  s.realHomeList     = canvasTex(SW, SH, (ctx) => drawRealScreen(ctx, real.homeList, { topBarBg: "#FFF8E1" }));
  s.realHomeActive   = canvasTex(SW, SH, (ctx) => drawRealScreen(ctx, real.homeActive, { topBarBg: "#FFF8E1" }));
  s.realPermPopup    = canvasTex(SW, SH, (ctx) => drawRealScreen(ctx, real.permPopup, { topBarBg: "#A6A297" }));
  s.realPermTop      = canvasTex(SW, SH, (ctx) => drawRealScreen(ctx, real.permTop, { topBarBg: "#FAFAFA" }));
  s.realPermDone     = canvasTex(SW, SH, (ctx) => drawRealScreen(ctx, real.permDone, { topBarBg: "#FAFAFA" }));
  s.realCreateTop    = canvasTex(SW, SH, (ctx) => drawRealScreen(ctx, real.createTop, { topBarBg: "#FFF8E1" }));
  s.realCreateBottom = canvasTex(SW, SH, (ctx) => drawRealScreen(ctx, real.createBottom, { topBarBg: "#FFF8E1" }));
  s.realBlockerPage  = canvasTex(SW, SH, (ctx) => drawRealScreen(ctx, real.blockerPage, { topBarBg: "#FF9234", darkStatus: true }));
  s.realBlockerStep3 = canvasTex(SW, SH, (ctx) => drawRealScreen(ctx, real.blockerStep3, { topBarBg: "#FF8A2B", darkStatus: true }));
  s.realCharGallery  = canvasTex(SW, SH, (ctx) => drawRealScreen(ctx, real.charGallery, { topBarBg: "#FFF8E1" }));
  s.realTimerRun     = canvasTex(SW, SH, (ctx) => drawRealScreen(ctx, real.timerRun, { topBarBg: "#FFFFFF" }));
  s.realTimerDone    = canvasTex(SW, SH, (ctx) => drawRealScreen(ctx, real.timerDone, { topBarBg: "#FFFFFF" }));
  s.realCampaignGrid = canvasTex(SW, SH, (ctx) => drawRealScreen(ctx, real.campaignGrid, { topBarBg: "#FFF8E1" }));
  s.realCampaign30d  = canvasTex(SW, SH, (ctx) => drawRealScreen(ctx, real.campaign30d, { topBarBg: "#A6A297" }));
  s.realHelpDialog   = canvasTex(SW, SH, (ctx) => drawRealScreen(ctx, real.helpDialog, { topBarBg: "#9C988D" }));
  s.realSettings     = canvasTex(SW, SH, (ctx) => drawRealScreen(ctx, real.settingsPage, { topBarBg: "#FFA726", darkStatus: true }));
  s.realLockTasks    = canvasTex(SW, SH, (ctx) => drawRealScreen(ctx, real.lockTasksSheet, { topBarBg: "#664023", darkStatus: true }));

  // 1. Habitmu Idle (exact Slide 01 design!)
  s.habitmuIdle = canvasTex(SW, SH, (ctx) => {
    ctx.fillStyle = "#FAFAFA";
    ctx.fillRect(0, 0, SW, SH);
    drawHeader(ctx, { showWarning: true });
    drawStatusCard(ctx, 152, 0, 0, 4, "08:40:21");
    ctx.fillStyle = "#9BA3B0";
    ctx.font = `800 16px ${FB}`;
    ctx.textAlign = "left";
    ctx.fillText("○  BELUM SELESAI", 34, 326);
    drawTaskCard(ctx, 350, { title: "Baca Buku", meta: "06:17  •  10m", color: "#FFA726" });
    drawTaskCard(ctx, 464, { title: "Merapikan Kamar", meta: "19:17  •  1m", color: "#FFA726" });
    drawTaskCard(ctx, 578, { title: "Membuat Konten Video", meta: "15:18  •  3j Pomodoro", color: "#EF5350" });
    drawTaskCard(ctx, 692, { title: "Lari Pagi 10 Putaran", meta: "10:19  •  1m", color: "#66BB6A" });
    drawBottomFabRow(ctx, false);
  });

  // 2. Permissions
  s.permissions = canvasTex(SW, SH, (ctx) => {
    ctx.fillStyle = "#FAFAFA";
    ctx.fillRect(0, 0, SW, SH);
    ctx.fillStyle = "#FFF8E1";
    ctx.fillRect(0, 0, SW, 146);
    drawStatusBar(ctx, false);
    ctx.fillStyle = "#2D2926";
    ctx.font = `700 30px ${FH}`;
    ctx.textAlign = "center";
    ctx.fillText("Perizinan Aplikasi", SW / 2, 102);

    const rows = [
      "Notifikasi",
      "Alarm Tepat Waktu",
      "Layanan Aksesibilitas",
      "Data Penggunaan",
      "Tampil di Atas Aplikasi",
      "Abaikan Hemat Baterai",
    ];
    rows.forEach((lbl, i) => {
      const y = 174 + i * 116;
      roundRect(ctx, 28, y, SW - 56, 94, 22);
      ctx.fillStyle = "#FFFFFF";
      ctx.fill();
      ctx.lineWidth = 2;
      ctx.strokeStyle = "#E8F5E9";
      ctx.stroke();
      ctx.fillStyle = "#66BB6A";
      ctx.beginPath();
      ctx.arc(72, y + 47, 18, 0, Math.PI * 2);
      ctx.fill();
      ctx.strokeStyle = "#fff";
      ctx.lineWidth = 4;
      ctx.beginPath();
      ctx.moveTo(64, y + 48);
      ctx.lineTo(70, y + 54);
      ctx.lineTo(82, y + 40);
      ctx.stroke();
      ctx.fillStyle = "#2D3436";
      ctx.font = `700 22px ${FB}`;
      ctx.textAlign = "left";
      ctx.textBaseline = "middle";
      ctx.fillText(lbl, 108, y + 47);
      roundRect(ctx, SW - 134, y + 30, 82, 34, 17);
      ctx.fillStyle = "#E8F5E9";
      ctx.fill();
      ctx.fillStyle = "#2E7D32";
      ctx.font = `800 14px ${FB}`;
      ctx.textAlign = "center";
      ctx.fillText("AKTIF", SW - 93, y + 47);
    });
  });

  // 3. Create Task (exact Slide 02 left phone!)
  s.createTask = canvasTex(SW, SH, (ctx) => {
    ctx.fillStyle = "#FFFDF9";
    ctx.fillRect(0, 0, SW, SH);
    ctx.fillStyle = "#FFF8E1";
    ctx.fillRect(0, 0, SW, 134);
    drawStatusBar(ctx, false);
    ctx.fillStyle = "#2D2926";
    ctx.font = `700 30px ${FH}`;
    ctx.textAlign = "center";
    ctx.fillText("Tugas Baru", SW / 2, 96);
    ctx.textAlign = "left";
    ctx.font = `700 32px ${FH}`;
    ctx.fillText("‹", 32, 94);

    // Nama Tugas
    ctx.fillStyle = "#4A4540";
    ctx.font = `800 17px ${FB}`;
    ctx.fillText("Nama Tugas", 34, 168);
    roundRect(ctx, 30, 188, SW - 60, 68, 18);
    ctx.fillStyle = "#FFFFFF";
    ctx.fill();
    ctx.lineWidth = 2.4;
    ctx.strokeStyle = "#E5E7EB";
    ctx.stroke();
    ctx.fillStyle = "#1E1D24";
    ctx.font = `700 22px ${FB}`;
    ctx.fillText("Membuat Konten Video", 52, 223);

    // Catatan
    ctx.fillStyle = "#4A4540";
    ctx.font = `800 17px ${FB}`;
    ctx.fillText("Catatan (opsional)", 34, 290);
    roundRect(ctx, 30, 310, SW - 60, 88, 18);
    ctx.fillStyle = "#FFFFFF";
    ctx.fill();
    ctx.lineWidth = 2;
    ctx.strokeStyle = "#E5E7EB";
    ctx.stroke();
    ctx.fillStyle = "#6B7280";
    ctx.font = `600 17.5px ${FB}`;
    ctx.fillText("Rekam video utama, rapikan transisi,", 50, 342);
    ctx.fillText("lalu cek audio sebelum unggah.", 50, 368);

    // Pengingat & Prioritas
    ctx.fillStyle = "#4A4540";
    ctx.font = `800 17px ${FB}`;
    ctx.fillText("Pengingat", 34, 434);
    ctx.fillText("Prioritas", 288, 434);
    roundRect(ctx, 30, 454, 232, 66, 16);
    ctx.fillStyle = "#FFFFFF";
    ctx.fill();
    ctx.strokeStyle = "#E5E7EB";
    ctx.stroke();
    ctx.fillStyle = "#1E1D24";
    ctx.font = `700 23px ${FH}`;
    ctx.fillText("09:00", 54, 488);

    roundRect(ctx, 286, 454, 224, 66, 16);
    ctx.fillStyle = "#FFFFFF";
    ctx.fill();
    ctx.strokeStyle = "#E5E7EB";
    ctx.stroke();
    ctx.fillStyle = "#FFA726";
    ctx.beginPath();
    ctx.arc(312, 487, 7, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#2E2A26";
    ctx.font = `700 20px ${FH}`;
    ctx.fillText("SEDANG", 332, 488);

    // Ulangi Hari
    ctx.fillStyle = "#4A4540";
    ctx.font = `800 17px ${FB}`;
    ctx.fillText("Ulangi Hari", 34, 558);
    ctx.fillStyle = "#E67700";
    ctx.textAlign = "right";
    ctx.fillText("Setiap Hari", SW - 34, 558);
    const days = ["S", "S", "R", "K", "J", "S", "M"];
    days.forEach((d, i) => {
      const cx = 62 + i * 69;
      ctx.beginPath();
      ctx.arc(cx, 608, 25, 0, Math.PI * 2);
      ctx.fillStyle = "#FF9800";
      ctx.fill();
      ctx.fillStyle = "#FFFFFF";
      ctx.font = `700 19px ${FH}`;
      ctx.textAlign = "center";
      ctx.fillText(d, cx, 609);
    });

    // Waktu: Normal vs Pomodoro segmented toggle
    ctx.textAlign = "left";
    ctx.fillStyle = "#4A4540";
    ctx.font = `800 17px ${FB}`;
    ctx.fillText("Waktu", 34, 676);
    roundRect(ctx, 30, 698, SW - 60, 64, 18);
    ctx.fillStyle = "#ECEFF3";
    ctx.fill();
    ctx.fillStyle = "#64748B";
    ctx.font = `700 20px ${FH}`;
    ctx.textAlign = "center";
    ctx.fillText("Normal", 148, 731);
    roundRect(ctx, 276, 704, 228, 52, 14);
    ctx.fillStyle = "#FFFFFF";
    ctx.fill();
    ctx.lineWidth = 2;
    ctx.strokeStyle = "#FFA726";
    ctx.stroke();
    ctx.fillStyle = "#E67700";
    ctx.fillText("Pomodoro", 390, 731);

    roundRect(ctx, 30, 782, SW - 60, 74, 18);
    ctx.fillStyle = "#FFFFFF";
    ctx.fill();
    ctx.lineWidth = 2;
    ctx.strokeStyle = "#E5E7EB";
    ctx.stroke();
    ctx.fillStyle = "#1E1D24";
    ctx.font = `700 24px ${FH}`;
    ctx.textAlign = "left";
    ctx.fillText("3 Jam", 56, 820);
    ctx.fillStyle = "#8C6239";
    ctx.font = `700 16px ${FB}`;
    ctx.fillText("6 sesi • 25 mnt fokus + 5 mnt istirahat tiap siklus.", 36, 886);

    roundRect(ctx, 30, SH - 142, SW - 60, 76, 28);
    ctx.fillStyle = orangeBtnGrad(ctx, 30, SH - 142, SW - 60, 76);
    ctx.fill();
    ctx.fillStyle = "#FFFFFF";
    ctx.font = `700 24px ${FH}`;
    ctx.textAlign = "center";
    ctx.fillText("SIMPAN TUGAS", SW / 2, SH - 103);
  });

  // 4. Blocker Modes (Authentic Light-Mode BlockerModePickerDialog over dimmed real Home!)
  s.blockerModes = canvasTex(SW, SH, (ctx) => {
    if (real.homeWarn) {
      drawRealScreen(ctx, real.homeWarn, { topBarBg: "#FFF8E1" });
    } else {
      ctx.fillStyle = "#F6F7FA";
      ctx.fillRect(0, 0, SW, SH);
      drawHeader(ctx, { showWarning: false });
    }
    ctx.fillStyle = "rgba(30,24,18,0.45)";
    ctx.fillRect(0, 0, SW, SH);
    roundRect(ctx, 34, 278, SW - 68, 542, 34);
    ctx.fillStyle = "#FFFFFF";
    ctx.fill();
    ctx.lineWidth = 2;
    ctx.strokeStyle = "#ECEFF3";
    ctx.stroke();

    ctx.fillStyle = "#2D3142";
    ctx.font = `700 30px ${FH}`;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("Pilih Mode", SW / 2, 326);

    // Card 1: Blokir Langsung
    roundRect(ctx, 56, 398, SW - 112, 182, 24);
    ctx.fillStyle = "#FFF3E0";
    ctx.fill();
    ctx.lineWidth = 4;
    ctx.strokeStyle = "#FF9800";
    ctx.stroke();
    ctx.fillStyle = "#FF9800";
    ctx.beginPath();
    ctx.arc(108, 489, 28, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#FFFFFF";
    ctx.font = `700 24px ${FH}`;
    ctx.fillText("🛡", 108, 490);
    ctx.textAlign = "left";
    ctx.fillStyle = "#E65100";
    ctx.font = `700 25px ${FH}`;
    ctx.fillText("Blokir Langsung", 152, 469);
    ctx.fillStyle = "#5D4037";
    ctx.font = `700 17.5px ${FB}`;
    ctx.fillText("Kunci aplikasi sebelum tugas", 152, 503);
    ctx.fillText("harian selesai.", 152, 527);

    // Card 2: Batas Pemakaian
    roundRect(ctx, 56, 600, SW - 112, 182, 24);
    ctx.fillStyle = "#E0F2F1";
    ctx.fill();
    ctx.lineWidth = 3;
    ctx.strokeStyle = "#26A69A";
    ctx.stroke();
    ctx.fillStyle = "#26A69A";
    ctx.beginPath();
    ctx.arc(108, 691, 28, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#FFFFFF";
    ctx.font = `700 24px ${FH}`;
    ctx.textAlign = "center";
    ctx.fillText("⏱", 108, 692);
    ctx.textAlign = "left";
    ctx.fillStyle = "#00695C";
    ctx.font = `700 25px ${FH}`;
    ctx.fillText("Batas Pemakaian", 152, 671);
    ctx.fillStyle = "#37474F";
    ctx.font = `700 17.5px ${FB}`;
    ctx.fillText("Beri jatah waktu harian", 152, 705);
    ctx.fillText("(1–480 mnt) sebelum terkunci.", 152, 729);
  });

  // 5. Select Apps — 4 interactive checkable states (0, 1, 2, 3 checked — ZERO third-party logos!)
  function makeSelectApps(checkedCount) {
    return canvasTex(SW, SH, (ctx) => {
      ctx.fillStyle = "#FAFAFA";
      ctx.fillRect(0, 0, SW, SH);
      const hg = ctx.createLinearGradient(0, 0, SW, 286);
      hg.addColorStop(0, "#FFA726");
      hg.addColorStop(1, "#F57C00");
      ctx.fillStyle = hg;
      roundRect(ctx, 0, 0, SW, 300, 0);
      ctx.fill();
      ctx.fillStyle = "#FAFAFA";
      ctx.fillRect(0, 276, SW, 30);
      roundRect(ctx, 0, 240, SW, 60, 30);
      ctx.fillStyle = "#FAFAFA";
      ctx.fill();

      drawStatusBar(ctx, true);
      ctx.fillStyle = "#FFFFFF";
      ctx.font = `700 28px ${FH}`;
      ctx.textAlign = "center";
      ctx.fillText("Atur Mode Fokus", SW / 2, 92);
      ctx.textAlign = "left";
      ctx.font = `700 30px ${FH}`;
      ctx.fillText("‹", 32, 90);

      for (let i = 0; i < 3; i++) {
        roundRect(ctx, 32 + i * 162, 126, 152, 7, 4);
        ctx.fillStyle = i === 0 ? "#FFFFFF" : "rgba(255,255,255,0.38)";
        ctx.fill();
      }
      ctx.fillStyle = "rgba(255,255,255,0.92)";
      ctx.font = `800 14.5px ${FB}`;
      ctx.fillText("LANGKAH 1 DARI 3", 32, 162);
      ctx.fillStyle = "#FFFFFF";
      ctx.font = `700 27px ${FH}`;
      ctx.fillText("Aplikasi apa yang ingin dikunci?", 32, 198);
      ctx.fillStyle = "rgba(255,255,255,0.90)";
      ctx.font = `600 16.5px ${FB}`;
      ctx.fillText("Pilih aplikasi yang sering mengganggu fokusmu.", 32, 230);

      roundRect(ctx, 30, 302, SW - 60, 56, 28);
      ctx.fillStyle = "#FFFFFF";
      ctx.fill();
      ctx.strokeStyle = "#E5E7EB";
      ctx.lineWidth = 2;
      ctx.stroke();
      ctx.fillStyle = "#94A3B8";
      ctx.font = `600 18px ${FB}`;
      ctx.fillText("Cari aplikasi pengganggu...", 58, 331);

      const apps = [
        { n: "Video Pendek", d: "Hiburan & Scroll", c: "#1F2937" },
        { n: "Media Sosial", d: "Feed & Stories", c: "#6366F1" },
        { n: "Streaming Video", d: "Tontonan & Klip", c: "#0EA5E9" },
        { n: "Game Santai", d: "Permainan", c: "#3B82F6" },
        { n: "Chat & Forum", d: "Komunitas", c: "#10B981" },
      ];
      apps.forEach((a, i) => {
        const on = i < checkedCount;
        const y = 382 + i * 96;
        roundRect(ctx, 28, y, SW - 56, 82, 20);
        ctx.fillStyle = on ? "#FFF8ED" : "#FFFFFF";
        ctx.fill();
        ctx.lineWidth = on ? 2.6 : 1.8;
        ctx.strokeStyle = on ? "#FFA726" : "#EAECEF";
        ctx.stroke();
        roundRect(ctx, 44, y + 15, 52, 52, 14);
        ctx.fillStyle = a.c;
        ctx.fill();
        ctx.fillStyle = "#1E293B";
        ctx.font = `800 20px ${FB}`;
        ctx.textAlign = "left";
        ctx.fillText(a.n, 112, y + 32);
        ctx.fillStyle = "#64748B";
        ctx.font = `600 15px ${FB}`;
        ctx.fillText(a.d, 112, y + 56);
        roundRect(ctx, SW - 88, y + 24, 34, 34, 9);
        if (on) {
          ctx.fillStyle = "#FF9800";
          ctx.fill();
          ctx.strokeStyle = "#fff";
          ctx.lineWidth = 4;
          ctx.lineCap = "round";
          ctx.lineJoin = "round";
          ctx.beginPath();
          ctx.moveTo(SW - 80, y + 42);
          ctx.lineTo(SW - 73, y + 49);
          ctx.lineTo(SW - 61, y + 34);
          ctx.stroke();
        } else {
          ctx.strokeStyle = "#CBD5E1";
          ctx.lineWidth = 2.6;
          ctx.stroke();
        }
      });

      ctx.textAlign = "center";
      ctx.fillStyle = "#64748B";
      ctx.font = `700 16px ${FB}`;
      ctx.fillText(checkedCount === 0 ? "Pilih minimal 1 aplikasi" : `${checkedCount} aplikasi dipilih`, SW / 2, SH - 148);
      roundRect(ctx, 30, SH - 122, SW - 60, 70, 35);
      ctx.fillStyle = checkedCount > 0 ? orangeBtnGrad(ctx, 30, SH - 122, SW - 60, 70) : "#FDE2B8";
      ctx.fill();
      ctx.fillStyle = "#FFFFFF";
      ctx.font = `700 24px ${FH}`;
      ctx.fillText("LANJUT", SW / 2, SH - 86);
    });
  }
  s.selectApps0 = makeSelectApps(0);
  s.selectApps1 = makeSelectApps(1);
  s.selectApps2 = makeSelectApps(2);
  s.selectApps3 = makeSelectApps(3);
  s.selectApps = s.selectApps3;

  // 6. Block Overlay (exact Slide 05 real BlockOverlay.kt!)
  s.blockOverlay = canvasTex(SW, SH, (ctx) => {
    const gr = ctx.createLinearGradient(0, 0, 0, SH);
    gr.addColorStop(0, "#1A1826");
    gr.addColorStop(1, "#2A243C");
    ctx.fillStyle = gr;
    ctx.fillRect(0, 0, SW, SH);
    drawStatusBar(ctx, true);

    // Subtle dimmed modal card
    roundRect(ctx, 34, 198, SW - 68, 708, 36);
    ctx.fillStyle = "#1E1D2A";
    ctx.fill();
    ctx.lineWidth = 3;
    ctx.strokeStyle = "rgba(255,167,38,0.52)";
    ctx.stroke();

    // Top circular play crest
    ctx.fillStyle = "#2E2C3E";
    ctx.beginPath();
    ctx.arc(SW / 2, 198, 52, 0, Math.PI * 2);
    ctx.fill();
    ctx.lineWidth = 3;
    ctx.strokeStyle = "rgba(255,255,255,0.16)";
    ctx.stroke();
    ctx.strokeStyle = "#FFFFFF";
    ctx.lineWidth = 3;
    roundRect(ctx, SW / 2 - 20, 180, 40, 36, 9);
    ctx.stroke();
    ctx.fillStyle = "#FFFFFF";
    ctx.beginPath();
    ctx.moveTo(SW / 2 - 6, 190);
    ctx.lineTo(SW / 2 + 10, 198);
    ctx.lineTo(SW / 2 - 6, 206);
    ctx.closePath();
    ctx.fill();

    ctx.fillStyle = "#FFFFFF";
    ctx.font = `700 26px ${FH}`;
    ctx.textAlign = "center";
    ctx.fillText("Akses ke Video Pendek Dikunci", SW / 2, 290);
    ctx.fillStyle = "#FFB74D";
    ctx.font = `700 17.5px ${FB}`;
    ctx.fillText("Mode Fokus TrueHabit sedang berjalan.", SW / 2, 326);

    // Real TrueHabit character video frame!
    ctx.save();
    roundRect(ctx, 72, 364, SW - 144, 344, 24);
    ctx.clip();
    ctx.fillStyle = "#0F0D18";
    ctx.fillRect(72, 364, SW - 144, 344);
    drawImageCover(ctx, heroChar, 72, 364, SW - 144, 344);
    ctx.restore();
    roundRect(ctx, 72, 364, SW - 144, 344, 24);
    ctx.lineWidth = 2;
    ctx.strokeStyle = "rgba(255,255,255,0.16)";
    ctx.stroke();

    // ANIMASI pill inside video frame
    roundRect(ctx, 88, 380, 118, 30, 15);
    ctx.fillStyle = "rgba(0,0,0,0.58)";
    ctx.fill();
    ctx.fillStyle = "#FFFFFF";
    ctx.font = `700 14px ${FB}`;
    ctx.textAlign = "left";
    ctx.fillText("▶ ANIMASI", 104, 396);

    ctx.textAlign = "center";
    ctx.fillStyle = "#FFCC4D";
    ctx.font = `700 16.5px ${FB}`;
    ctx.fillText("Selesaikan dulu: Baca Buku, Merapikan Kamar", SW / 2, 744);
    ctx.fillText("(+2 lainnya)", SW / 2, 770);

    // Tutup & Kerjakan Tugas buttons
    roundRect(ctx, 62, 804, 198, 66, 33);
    ctx.fillStyle = "#2E2C3E";
    ctx.fill();
    ctx.lineWidth = 2;
    ctx.strokeStyle = "rgba(255,255,255,0.18)";
    ctx.stroke();
    ctx.fillStyle = "#FFFFFF";
    ctx.font = `700 21px ${FH}`;
    ctx.fillText("Tutup", 161, 838);

    roundRect(ctx, 276, 804, 202, 66, 33);
    ctx.fillStyle = orangeBtnGrad(ctx, 276, 804, 202, 66);
    ctx.fill();
    ctx.fillStyle = "#FFFFFF";
    ctx.fillText("Kerjakan Tugas", 377, 838);

    // Bottom X circle
    ctx.beginPath();
    ctx.arc(SW / 2, 982, 30, 0, Math.PI * 2);
    ctx.fillStyle = "rgba(255,255,255,0.16)";
    ctx.fill();
    ctx.fillStyle = "#FFFFFF";
    ctx.font = `700 28px ${FH}`;
    ctx.fillText("×", SW / 2, 984);
  });

  // 7. Screen Off (sleeping phone before FSI wake)
  s.screenOff = canvasTex(SW, SH, (ctx) => {
    ctx.fillStyle = "#0F1016";
    ctx.fillRect(0, 0, SW, SH);
    ctx.fillStyle = "rgba(255,255,255,0.22)";
    ctx.font = `700 96px ${FH}`;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("09:41", SW / 2, 340);
    ctx.font = `600 22px ${FB}`;
    ctx.fillText("Layar Terkunci", SW / 2, 420);
  });

  // 8. Full-Screen Intent Alarm — PURE WHITE LIGHT MODE (exact AlarmRingPage!)
  s.fsiAlarm = canvasTex(SW, SH, (ctx) => {
    ctx.fillStyle = "#FFFFFF";
    ctx.fillRect(0, 0, SW, SH);
    drawStatusBar(ctx, false);

    ctx.fillStyle = "#616161";
    ctx.font = `700 20px ${FH}`;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("T U G A S   H A R I   I N I", SW / 2, 168);

    ctx.fillStyle = "#1E1E24";
    ctx.font = `700 36px ${FH}`;
    ctx.fillText("Belajar Bahasa Inggris", SW / 2, 236);

    roundRect(ctx, 90, 286, SW - 180, 56, 16);
    ctx.fillStyle = "#F3F4F6";
    ctx.fill();
    ctx.fillStyle = "#52525B";
    ctx.font = `700 19px ${FB}`;
    ctx.fillText("Waktunya fokus • 1 Jam Pomodoro", SW / 2, 314);

    // Concentric soft orange pulsing circles + crisp alarm icon
    ctx.fillStyle = "rgba(255,152,0,0.12)";
    ctx.beginPath();
    ctx.arc(SW / 2, 540, 146, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "rgba(255,152,0,0.22)";
    ctx.beginPath();
    ctx.arc(SW / 2, 540, 102, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#FF9800";
    ctx.beginPath();
    ctx.arc(SW / 2, 536, 44, Math.PI, 0);
    ctx.lineTo(SW / 2 + 54, 578);
    ctx.lineTo(SW / 2 - 54, 578);
    ctx.closePath();
    ctx.fill();
    ctx.beginPath();
    ctx.arc(SW / 2, 592, 13, 0, Math.PI * 2);
    ctx.fill();

    // Primary orange button matching AlarmRingPage
    roundRect(ctx, 40, 836, SW - 80, 96, 26);
    ctx.fillStyle = orangeBtnGrad(ctx, 40, 836, SW - 80, 96);
    ctx.fill();
    ctx.fillStyle = "#FFFFFF";
    ctx.font = `700 24px ${FH}`;
    ctx.fillText("KERJAKAN SEKARANG", SW / 2, 884);

    roundRect(ctx, 40, 956, SW - 80, 74, 24);
    ctx.strokeStyle = "#E0E0E0";
    ctx.lineWidth = 2.5;
    ctx.stroke();
    ctx.fillStyle = "#616161";
    ctx.font = `700 20px ${FB}`;
    ctx.fillText("Tunda 5 Menit", SW / 2, 993);
  });

  // 8b. Pomodoro Phase FSI — PURE WHITE LIGHT MODE (exact AlarmRingPage Pomodoro phase!)
  s.fsiPomodoro = canvasTex(SW, SH, (ctx) => {
    ctx.fillStyle = "#FFFFFF";
    ctx.fillRect(0, 0, SW, SH);
    drawStatusBar(ctx, false);

    ctx.fillStyle = "#616161";
    ctx.font = `700 20px ${FH}`;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("F O K U S   S E L E S A I", SW / 2, 168);

    ctx.fillStyle = "#1E1E24";
    ctx.font = `700 36px ${FH}`;
    ctx.fillText("Waktunya Istirahat", SW / 2, 236);

    roundRect(ctx, 64, 286, SW - 128, 80, 16);
    ctx.fillStyle = "#F3F4F6";
    ctx.fill();
    ctx.fillStyle = "#52525B";
    ctx.font = `700 18px ${FB}`;
    ctx.fillText("Belajar Bahasa Inggris • Sesi 1/2 (5 mnt)", SW / 2, 314);
    ctx.fillStyle = "#71717A";
    ctx.font = `600 15.5px ${FB}`;
    ctx.fillText("Timer berjalan setelah tombol ditekan.", SW / 2, 344);

    // Concentric soft teal circles + coffee cup icon
    ctx.fillStyle = "rgba(38,166,154,0.12)";
    ctx.beginPath();
    ctx.arc(SW / 2, 540, 146, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "rgba(38,166,154,0.22)";
    ctx.beginPath();
    ctx.arc(SW / 2, 540, 102, 0, Math.PI * 2);
    ctx.fill();
    // Stylized coffee mug in teal
    ctx.fillStyle = "#00897B";
    roundRect(ctx, SW / 2 - 42, 512, 74, 58, 12);
    ctx.fill();
    ctx.lineWidth = 8;
    ctx.strokeStyle = "#00897B";
    ctx.beginPath();
    ctx.arc(SW / 2 + 34, 540, 16, -Math.PI * 0.5, Math.PI * 0.5);
    ctx.stroke();
    ctx.fillRect(SW / 2 - 50, 578, 96, 8);

    // Teal primary button
    roundRect(ctx, 40, 766, SW - 80, 96, 26);
    ctx.fillStyle = "#26A69A";
    ctx.fill();
    ctx.fillStyle = "#FFFFFF";
    ctx.font = `700 24px ${FH}`;
    ctx.fillText("MULAI ISTIRAHAT (5 MNT)", SW / 2, 814);

    // Outline secondary button
    roundRect(ctx, 40, 886, SW - 80, 76, 24);
    ctx.strokeStyle = "#D4D4D8";
    ctx.lineWidth = 2.6;
    ctx.stroke();
    ctx.fillStyle = "#616161";
    ctx.font = `700 20px ${FB}`;
    ctx.fillText("Nanti Saja", SW / 2, 924);
  });

  // 9. Habitmu Active (highlighted card sorted to very top!)
  s.habitmuActive = canvasTex(SW, SH, (ctx) => {
    ctx.fillStyle = "#FAFAFA";
    ctx.fillRect(0, 0, SW, SH);
    drawHeader(ctx, { showWarning: false });
    drawStatusCard(ctx, 152, 0, 0, 4, "08:35:10");
    ctx.fillStyle = "#9BA3B0";
    ctx.font = `800 16px ${FB}`;
    ctx.textAlign = "left";
    ctx.fillText("○  BELUM SELESAI", 34, 326);
    drawTaskCard(ctx, 350, {
      title: "Membuat Konten Video",
      meta: "15:18  •  Fokus 24:18",
      activeBadge: "●  SEDANG FOKUS ›",
      activeColor: "#FF8F00",
      bg: "#FFF6E6",
    });
    drawTaskCard(ctx, 504, { title: "Baca Buku", meta: "06:17  •  10m", color: "#FFA726" });
    drawTaskCard(ctx, 618, { title: "Merapikan Kamar", meta: "19:17  •  1m", color: "#FFA726" });
    drawTaskCard(ctx, 732, { title: "Lari Pagi 10 Putaran", meta: "10:19  •  1m", color: "#66BB6A" });
    drawBottomFabRow(ctx, false);
  });

  // 10. Pomodoro Ready (exact Slide 02 right phone + v2.0.4!)
  s.pomodoroReady = canvasTex(SW, SH, (ctx) => {
    ctx.fillStyle = "#FFFFFF";
    ctx.fillRect(0, 0, SW, SH);
    drawStatusBar(ctx, false);
    ctx.fillStyle = "#2E2A26";
    ctx.font = `700 30px ${FH}`;
    ctx.textAlign = "left";
    ctx.fillText("×", 34, 96);

    roundRect(ctx, 128, 150, SW - 256, 44, 22);
    ctx.fillStyle = "rgba(38,166,154,0.14)";
    ctx.fill();
    ctx.fillStyle = "#00796B";
    ctx.font = `700 18px ${FH}`;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("●  ISTIRAHAT • SESI 1/6", SW / 2, 172);

    ctx.fillStyle = "#1E1D24";
    ctx.font = `700 32px ${FH}`;
    ctx.fillText("Membuat Konten Video", SW / 2, 240);

    ctx.lineWidth = 22;
    ctx.strokeStyle = "#ECEFF1";
    ctx.beginPath();
    ctx.arc(SW / 2, 476, 148, 0, Math.PI * 2);
    ctx.stroke();
    ctx.strokeStyle = "#26A69A";
    ctx.lineCap = "round";
    ctx.beginPath();
    ctx.arc(SW / 2, 476, 148, -Math.PI / 2, Math.PI * 0.85);
    ctx.stroke();

    ctx.fillStyle = "#1E1D24";
    ctx.font = `700 72px ${FH}`;
    ctx.fillText("05:00", SW / 2, 456);
    ctx.fillStyle = "#64748B";
    ctx.font = `700 17.5px ${FB}`;
    ctx.fillText("Total sisa 02:35:00", SW / 2, 506);
    roundRect(ctx, 166, 532, SW - 332, 36, 18);
    ctx.fillStyle = "rgba(38,166,154,0.15)";
    ctx.fill();
    ctx.fillStyle = "#00796B";
    ctx.font = `700 16px ${FH}`;
    ctx.fillText("SIAP ISTIRAHAT", SW / 2, 550);

    roundRect(ctx, 50, 744, SW - 100, 84, 42);
    ctx.fillStyle = "#26A69A";
    ctx.fill();
    ctx.fillStyle = "#FFFFFF";
    ctx.font = `700 24px ${FH}`;
    ctx.fillText("Mulai Istirahat (5 mnt)", SW / 2, 786);

    roundRect(ctx, 118, 856, SW - 236, 62, 31);
    ctx.strokeStyle = "#FF8F00";
    ctx.lineWidth = 3;
    ctx.stroke();
    ctx.fillStyle = "#FF8F00";
    ctx.font = `700 20px ${FH}`;
    ctx.fillText("Matikan Bunyi", SW / 2, 887);
  });

  // 11. Timer Done
  s.timerDone = canvasTex(SW, SH, (ctx) => {
    ctx.fillStyle = "#FFFFFF";
    ctx.fillRect(0, 0, SW, SH);
    drawStatusBar(ctx, false);

    ctx.lineWidth = 22;
    ctx.strokeStyle = "#66BB6A";
    ctx.beginPath();
    ctx.arc(SW / 2, 415, 148, 0, Math.PI * 2);
    ctx.stroke();

    ctx.fillStyle = "#43A047";
    ctx.font = `700 66px ${FH}`;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("SELESAI!", SW / 2, 415);

    ctx.fillStyle = "#1E1D24";
    ctx.font = `700 32px ${FH}`;
    ctx.fillText("Tugas Otomatis Tercentang", SW / 2, 650);
    ctx.fillStyle = "#64748B";
    ctx.font = `700 21px ${FB}`;
    ctx.fillText("Aplikasi yang dikunci kini terbuka.", SW / 2, 698);

    roundRect(ctx, 50, 820, SW - 100, 82, 41);
    ctx.fillStyle = "#66BB6A";
    ctx.fill();
    ctx.fillStyle = "#FFFFFF";
    ctx.font = `700 24px ${FH}`;
    ctx.fillText("Kembali ke Beranda", SW / 2, 861);
  });

  // 12. Campaign Pro (exact Slide 04 real 2x2 grid with 4 real badges!)
  s.campaignPro = canvasTex(SW, SH, (ctx) => {
    ctx.fillStyle = "#FAFAFA";
    ctx.fillRect(0, 0, SW, SH);
    drawStatusBar(ctx, false);

    ctx.fillStyle = "#2E2A26";
    for (let i = 0; i < 3; i++) {
      roundRect(ctx, 30, 84 + i * 10, 28, 4, 2);
      ctx.fill();
    }
    ctx.textAlign = "left";
    ctx.font = `700 32px ${FH}`;
    ctx.fillText("Campaign", 74, 96);
    ctx.fillStyle = "#64748B";
    ctx.font = `600 15px ${FB}`;
    ctx.fillText("Selesaikan tugas, jaga streak & raih benefit istimewa", 30, 134);

    // 3 stat pills
    const stats = [
      { top: "★ 4 / 6", bot: "Pencapaian", c: "#1E293B" },
      { top: "30 Hari", bot: "Streak", c: "#E67700" },
      { top: "Unlimited", bot: "Slot Blokir", c: "#1B8F4C" },
    ];
    stats.forEach((st, i) => {
      const x = 28 + i * 165;
      roundRect(ctx, x, 162, 154, 72, 18);
      ctx.fillStyle = "#FFFFFF";
      ctx.fill();
      ctx.lineWidth = 1.6;
      ctx.strokeStyle = "#ECEFF3";
      ctx.stroke();
      ctx.textAlign = "center";
      ctx.fillStyle = st.c;
      ctx.font = `700 20px ${FH}`;
      ctx.fillText(st.top, x + 77, 190);
      ctx.fillStyle = "#64748B";
      ctx.font = `600 13.5px ${FB}`;
      ctx.fillText(st.bot, x + 77, 214);
    });

    ctx.fillStyle = "#94A3B8";
    ctx.font = `600 13.5px ${FB}`;
    ctx.textAlign = "center";
    ctx.fillText("Pencapaian terbuka otomatis berada di urutan paling atas", SW / 2, 260);

    const cards = [
      { x: 28, y: 286, img: badge30, tag: "Streak", status: "Aktif", prog: "30/30 Hr", title: "Pejuang 30 Hari", btn: "Pro Access", btnBg: "#F57C00", btnFg: "#FFF" },
      { x: 278, y: 286, img: badge14, tag: "Streak", status: "Aktif", prog: "14/14 Hr", title: "Disiplin 14 Hari", btn: "+1 Slot Blokir", btnBg: "#FFF3E0", btnFg: "#C96A00" },
      { x: 28, y: 660, img: badge7, tag: "Streak", status: "Aktif", prog: "7/7 Hr", title: "Fokus 7 Hari", btn: "Karakter Video 5", btnBg: "#FFF3E0", btnFg: "#C96A00" },
      { x: 278, y: 660, img: badgeBronze, tag: "Akumulasi", status: "Diklaim", prog: "1/1", title: "Langkah Awal", btn: "Lencana Perunggu", btnBg: "#FFF3E0", btnFg: "#C96A00" },
    ];
    cards.forEach((c) => {
      roundRect(ctx, c.x, c.y, 234, 348, 22);
      ctx.fillStyle = "#FFFFFF";
      ctx.fill();
      ctx.lineWidth = c.btnBg === "#F57C00" ? 2.5 : 1.6;
      ctx.strokeStyle = c.btnBg === "#F57C00" ? "#FF9800" : "#EAECEF";
      ctx.stroke();

      ctx.textAlign = "left";
      ctx.fillStyle = "#64748B";
      ctx.font = `700 13px ${FB}`;
      ctx.fillText(c.tag, c.x + 16, c.y + 24);
      roundRect(ctx, c.x + 158, c.y + 12, 60, 22, 11);
      ctx.fillStyle = "#E8F5E9";
      ctx.fill();
      ctx.textAlign = "center";
      ctx.fillStyle = "#2E7D32";
      ctx.font = `800 11.5px ${FB}`;
      ctx.fillText(c.status, c.x + 188, c.y + 24);

      drawImageContain(ctx, c.img, c.x + 28, c.y + 42, 178, 168);

      roundRect(ctx, c.x + 74, c.y + 216, 86, 26, 13);
      ctx.fillStyle = c.tag === "Akumulasi" ? "#2E7D32" : "#E67700";
      ctx.fill();
      ctx.fillStyle = "#FFFFFF";
      ctx.font = `800 12.5px ${FB}`;
      ctx.fillText(c.prog, c.x + 117, c.y + 230);

      ctx.fillStyle = "#1E293B";
      ctx.font = `700 20px ${FH}`;
      ctx.fillText(c.title, c.x + 117, c.y + 266);

      roundRect(ctx, c.x + 16, c.y + 292, 202, 42, 14);
      ctx.fillStyle = c.btnBg === "#F57C00" ? orangeBtnGrad(ctx, c.x + 16, c.y + 292, 202, 42) : c.btnBg;
      ctx.fill();
      ctx.fillStyle = c.btnFg;
      ctx.font = `800 14px ${FB}`;
      ctx.fillText(c.btn, c.x + 117, c.y + 314);
    });
  });

  // 13. Help Tour
  s.helpTour = canvasTex(SW, SH, (ctx) => {
    ctx.fillStyle = "#FAFAFA";
    ctx.fillRect(0, 0, SW, SH);
    drawHeader(ctx, { showWarning: false });
    drawStatusCard(ctx, 152, 100, 4, 4, "07:12:04");
    drawTaskCard(ctx, 350, { title: "Baca Buku", meta: "06:17  •  10m", done: true });
    drawTaskCard(ctx, 464, { title: "Merapikan Kamar", meta: "19:17  •  1m", done: true });
    drawTaskCard(ctx, 578, { title: "Membuat Konten Video", meta: "15:18  •  3j Pomodoro", done: true });
    roundRect(ctx, 34, SH - 290, SW - 68, 134, 24);
    ctx.fillStyle = "#FFF8E1";
    ctx.fill();
    ctx.lineWidth = 3;
    ctx.strokeStyle = "#FFA726";
    ctx.stroke();
    drawImageContain(ctx, logo, 54, SH - 266, 86, 86);
    ctx.fillStyle = "#D96B00";
    ctx.font = `700 22px ${FH}`;
    ctx.textAlign = "left";
    ctx.textBaseline = "middle";
    ctx.fillText("Panduan Interaktif", 158, SH - 242);
    ctx.fillStyle = "#4A3728";
    ctx.font = `700 18px ${FB}`;
    ctx.fillText("Ketuk ? untuk Tour Aplikasi", 158, SH - 204);
    drawBottomFabRow(ctx, true);
  });

  // Floating slabs (bright clean aesthetic matching slides)
  s.slabStatus = canvasTex(520, 170, (ctx, w, h) => {
    roundRect(ctx, 6, 6, w - 12, h - 12, 26);
    ctx.fillStyle = "#FFFFFF";
    ctx.fill();
    ctx.lineWidth = 4;
    ctx.strokeStyle = "#FFA726";
    ctx.stroke();
    ctx.lineWidth = 10;
    ctx.strokeStyle = "#F0F1F4";
    ctx.beginPath();
    ctx.arc(82, h / 2, 46, 0, Math.PI * 2);
    ctx.stroke();
    ctx.strokeStyle = "#FFA726";
    ctx.lineCap = "round";
    ctx.beginPath();
    ctx.arc(82, h / 2, 46, -Math.PI / 2, Math.PI * 0.65);
    ctx.stroke();
    ctx.fillStyle = "#2D3436";
    ctx.font = `700 26px ${FH}`;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("75%", 82, h / 2);
    ctx.textAlign = "left";
    ctx.fillStyle = "#7B8391";
    ctx.font = `700 18px ${FB}`;
    ctx.fillText("Status Tugas", 158, 46);
    ctx.fillStyle = "#2D3436";
    ctx.font = `700 30px ${FH}`;
    ctx.fillText("3 dari 4 Selesai", 158, 86);
    ctx.fillStyle = "#E67700";
    ctx.font = `800 20px ${FB}`;
    ctx.fillText("Reset: 08:40:21", 158, 126);
  });

  s.slabTaskCard = canvasTex(520, 150, (ctx, w, h) => {
    roundRect(ctx, 6, 6, w - 12, h - 12, 24);
    ctx.fillStyle = "#FFF7E8";
    ctx.fill();
    ctx.lineWidth = 4;
    ctx.strokeStyle = "#FF8F00";
    ctx.stroke();
    ctx.save();
    roundRect(ctx, 6, 6, w - 12, h - 12, 24);
    ctx.clip();
    ctx.fillStyle = "#FF8F00";
    ctx.fillRect(6, 6, 14, h - 12);
    ctx.restore();
    roundRect(ctx, 42, 24, 196, 30, 15);
    ctx.fillStyle = "rgba(255,143,0,0.18)";
    ctx.fill();
    ctx.fillStyle = "#D96B00";
    ctx.font = `700 15px ${FH}`;
    ctx.textAlign = "left";
    ctx.textBaseline = "middle";
    ctx.fillText("●  SEDANG FOKUS ›", 58, 39);
    ctx.fillStyle = "#1E293B";
    ctx.font = `700 26px ${FH}`;
    ctx.fillText("Membuat Konten Video", 42, 86);
    ctx.fillStyle = "#64748B";
    ctx.font = `700 19px ${FB}`;
    ctx.fillText("15:18  •  Fokus 24:18", 42, 120);
  });

  s.slabDirect = canvasTex(420, 170, (ctx, w, h) => {
    roundRect(ctx, 6, 6, w - 12, h - 12, 26);
    ctx.fillStyle = "#FFF3E0";
    ctx.fill();
    ctx.lineWidth = 5;
    ctx.strokeStyle = "#FFA726";
    ctx.stroke();
    ctx.fillStyle = "#E65100";
    ctx.font = `700 32px ${FH}`;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("Blokir Langsung", w / 2, 62);
    ctx.fillStyle = "#5D4037";
    ctx.font = `700 22px ${FB}`;
    ctx.fillText("Kunci total sebelum tuntas", w / 2, 114);
  });

  s.slabLimit = canvasTex(420, 170, (ctx, w, h) => {
    roundRect(ctx, 6, 6, w - 12, h - 12, 26);
    ctx.fillStyle = "#E0F2F1";
    ctx.fill();
    ctx.lineWidth = 5;
    ctx.strokeStyle = "#26A69A";
    ctx.stroke();
    ctx.fillStyle = "#00695C";
    ctx.font = `700 32px ${FH}`;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("Batas Pemakaian", w / 2, 62);
    ctx.fillStyle = "#37474F";
    ctx.font = `700 22px ${FB}`;
    ctx.fillText("Jatah harian → auto kunci", w / 2, 114);
  });

  s.slabKeyLabel = canvasTex(440, 96, (ctx, w, h) => {
    roundRect(ctx, 6, 6, w - 12, h - 12, 28);
    ctx.fillStyle = "#F58A07";
    ctx.fill();
    ctx.fillStyle = "#FFFFFF";
    ctx.font = `700 30px ${FH}`;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("Tugas Pembuka Kunci", w / 2, h / 2 + 1);
  });

  // Real character frame + Slide 05 Video Custom trim bar
  s.slabMascotPop = canvasTex(480, 260, (ctx, w, h) => {
    roundRect(ctx, 8, 8, w - 16, h - 16, 30);
    ctx.fillStyle = "#FFFFFF";
    ctx.fill();
    ctx.lineWidth = 5;
    ctx.strokeStyle = "#FFA726";
    ctx.stroke();
    ctx.save();
    roundRect(ctx, 24, 28, 178, 204, 22);
    ctx.clip();
    drawImageCover(ctx, altChar, 24, 28, 178, 204);
    ctx.restore();
    ctx.textAlign = "left";
    ctx.textBaseline = "middle";
    ctx.fillStyle = "#E67700";
    ctx.font = `700 25px ${FH}`;
    ctx.fillText("Video Custom", 220, 74);
    ctx.fillStyle = "#2E2A26";
    ctx.font = `700 19.5px ${FB}`;
    ctx.fillText("Potong 1–10 detik", 220, 114);
    ctx.fillStyle = "#64748B";
    ctx.font = `700 16px ${FB}`;
    ctx.fillText("00:00 — 00:10", 220, 152);
    // Mini trim bar matching Slide 05!
    roundRect(ctx, 220, 176, 220, 32, 10);
    ctx.fillStyle = "#1E1D2A";
    ctx.fill();
    roundRect(ctx, 248, 176, 164, 32, 8);
    ctx.strokeStyle = "#FFA726";
    ctx.lineWidth = 4;
    ctx.stroke();
  });

  s.slabProChip = canvasTex(380, 110, (ctx, w, h) => {
    roundRect(ctx, 6, 6, w - 12, h - 12, 30);
    ctx.fillStyle = "#FFFFFF";
    ctx.fill();
    ctx.lineWidth = 5;
    ctx.strokeStyle = "#FFA726";
    ctx.stroke();
    ctx.fillStyle = "#D96B00";
    ctx.font = `700 32px ${FH}`;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("Pro Access Gratis", w / 2, h / 2 + 2);
  });

  s.slabWarning = canvasTex(220, 100, (ctx, w, h) => {
    roundRect(ctx, 6, 6, w - 12, h - 12, 26);
    ctx.fillStyle = "#EF5350";
    ctx.fill();
    ctx.fillStyle = "#FFFFFF";
    ctx.font = `700 30px ${FH}`;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("⚠  IZIN", w / 2, h / 2 + 1);
  });

  return s;
}

/* === LIVE 60fps INTERACTIVE DRAWERS (consistent 4 tasks across Beats 09 & 10!) === */
export function drawHabitmuLive(ctx, st = {}) {
  const {
    rejectShakePx = 0,
    showRejectToast = false,
    rejectFlash = 0,
    cardTapGlow = 0,
    liftT = 0,
    timerText = "24:58",
    completeT = 0,
  } = st;

  ctx.fillStyle = "#FAFAFA";
  ctx.fillRect(0, 0, SW, SH);
  drawHeader(ctx, { showWarning: false });

  const pct = Math.round(completeT * 25);
  const doneCount = completeT >= 0.5 ? 1 : 0;
  drawStatusCard(ctx, 152, pct, doneCount, 4, completeT > 0 ? "08:05:12" : "08:35:10");

  ctx.fillStyle = "#9BA3B0";
  ctx.font = `800 16px ${FB}`;
  ctx.textAlign = "left";
  ctx.fillText("○  BELUM SELESAI", 34, 326);

  // Smooth vertical reorder: card #3 ("Membuat Konten Video") slides UP to slot #1!
  const yBaca = 350 + liftT * 154;
  const yKamar = 464 + liftT * 154;
  const yKonten = 578 + liftT * (350 - 578);
  const yLari = 692 + liftT * 40;

  drawTaskCard(ctx, yBaca, { title: "Baca Buku", meta: "06:17  •  10m", color: "#FFA726" });
  drawTaskCard(ctx, yKamar, { title: "Merapikan Kamar", meta: "19:17  •  1m", color: "#FFA726" });
  drawTaskCard(ctx, yLari, { title: "Lari Pagi 10 Putaran", meta: "10:19  •  1m", color: "#66BB6A" });

  // Target card #3 drawn on top so it visually glides cleanly above the others
  const isDone = completeT >= 0.5;
  const isActive = liftT > 0.15 && completeT < 0.05;
  const bg = cardTapGlow > 0.05
    ? "#FFE9C2"
    : (isDone ? "#F2FBF3" : (isActive ? "#FFF6E6" : "#FFFFFF"));

  ctx.save();
  drawTaskCard(ctx, yKonten, {
    title: "Membuat Konten Video",
    meta: isDone ? "Selesai otomatis • 3j Pomodoro" : (isActive ? `15:18  •  Fokus ${timerText}` : "15:18  •  3j Pomodoro"),
    color: isDone ? "#66BB6A" : "#EF5350",
    done: isDone,
    activeBadge: isActive ? "●  SEDANG FOKUS ›" : null,
    activeColor: "#FF8F00",
    bg,
  });

  // Live rejected manual checkbox feedback (shake + red X border)
  if (rejectFlash > 0.01 && liftT < 0.05) {
    const cbx = 54 + rejectShakePx;
    const cby = yKonten + 98 / 2 - 17;
    roundRect(ctx, cbx - 2, cby - 2, 38, 38, 10);
    ctx.fillStyle = `rgba(239,83,80,${0.18 + rejectFlash * 0.25})`;
    ctx.fill();
    ctx.lineWidth = 3.6;
    ctx.strokeStyle = "#EF5350";
    ctx.stroke();
    ctx.strokeStyle = "#D32F2F";
    ctx.lineWidth = 4;
    ctx.lineCap = "round";
    ctx.beginPath();
    ctx.moveTo(cbx + 9, cby + 9);
    ctx.lineTo(cbx + 25, cby + 25);
    ctx.moveTo(cbx + 25, cby + 9);
    ctx.lineTo(cbx + 9, cby + 25);
    ctx.stroke();
  }
  ctx.restore();

  // Toast message matching TrueHabit behavior when checkbox is tapped manually
  if (showRejectToast) {
    ctx.save();
    ctx.shadowColor = "rgba(0,0,0,0.22)";
    ctx.shadowBlur = 16;
    ctx.shadowOffsetY = 6;
    roundRect(ctx, 48, SH - 216, SW - 96, 58, 18);
    ctx.fillStyle = "#2D2926";
    ctx.fill();
    ctx.restore();
    ctx.fillStyle = "#FFFFFF";
    ctx.font = `700 18.5px ${FB}`;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("Tugas diselesaikan lewat timer", SW / 2, SH - 187);
  }

  drawBottomFabRow(ctx, false);
}

export function drawPomodoroFinishLive(ctx, progress = 0, secondsLeft = 3) {
  const finished = progress >= 0.99;
  ctx.fillStyle = "#FFFFFF";
  ctx.fillRect(0, 0, SW, SH);
  drawStatusBar(ctx, false);

  ctx.fillStyle = "#2E2A26";
  ctx.font = `700 32px ${FH}`;
  ctx.textAlign = "left";
  ctx.fillText("×", 34, 96);

  // Eyebrow pill
  roundRect(ctx, SW / 2 - 124, 154, 248, 42, 21);
  ctx.fillStyle = finished ? "#E8F5E9" : "#FFF3E0";
  ctx.fill();
  ctx.fillStyle = finished ? "#2E7D32" : "#E67700";
  ctx.font = `700 17.5px ${FH}`;
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  ctx.fillText(finished ? "✓  FOKUS TUNTAS" : "FOKUS • SESI 6/6", SW / 2, 175);

  ctx.fillStyle = "#1E1D24";
  ctx.font = `700 31px ${FH}`;
  ctx.fillText("Membuat Konten Video", SW / 2, 246);

  const cx = SW / 2, cy = 486, r = 148;
  ctx.lineWidth = 22;
  ctx.strokeStyle = "#ECEFF1";
  ctx.beginPath();
  ctx.arc(cx, cy, r, 0, Math.PI * 2);
  ctx.stroke();

  ctx.strokeStyle = finished ? "#66BB6A" : "#FF9800";
  ctx.lineCap = "round";
  ctx.beginPath();
  const frac = finished ? 1 : Math.min(1, 0.85 + progress * 0.15);
  ctx.arc(cx, cy, r, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * frac);
  ctx.stroke();

  const secStr = finished ? "00:00" : `00:0${Math.max(0, secondsLeft)}`;
  ctx.fillStyle = finished ? "#43A047" : "#1E1D24";
  ctx.font = `700 72px ${FH}`;
  ctx.fillText(secStr, cx, finished ? 464 : 482);

  if (finished) {
    roundRect(ctx, cx - 78, 520, 156, 36, 18);
    ctx.fillStyle = "#E8F5E9";
    ctx.fill();
    ctx.fillStyle = "#2E7D32";
    ctx.font = `700 16.5px ${FH}`;
    ctx.fillText("SELESAI!", cx, 538);

    ctx.fillStyle = "#1E1D24";
    ctx.font = `700 28px ${FH}`;
    ctx.fillText("Selamat! Fokus Selesai 🎉", cx, 742);
    ctx.fillStyle = "#64748B";
    ctx.font = `700 19px ${FB}`;
    ctx.fillText("Tugas otomatis tercentang untuk hari ini.", cx, 784);

    roundRect(ctx, 48, 862, SW - 96, 82, 41);
    ctx.fillStyle = orangeBtnGrad(ctx, 48, 862, SW - 96, 82);
    ctx.fill();
    ctx.fillStyle = "#FFFFFF";
    ctx.font = `700 24px ${FH}`;
    ctx.fillText("Kembali ke Beranda", cx, 903);
  } else {
    ctx.fillStyle = "#64748B";
    ctx.font = `700 18.5px ${FB}`;
    ctx.fillText("Menyelesaikan sesi terakhir...", cx, 542);

    ctx.beginPath();
    ctx.arc(cx - 32, 796, 40, 0, Math.PI * 2);
    ctx.fillStyle = "#FFFFFF";
    ctx.fill();
    ctx.lineWidth = 2;
    ctx.strokeStyle = "#ECEFF3";
    ctx.stroke();
    ctx.fillStyle = "#FF9800";
    ctx.fillRect(cx - 43, 779, 8, 34);
    ctx.fillRect(cx - 28, 779, 8, 34);
    ctx.fillStyle = "#1E1D24";
    ctx.font = `700 24px ${FH}`;
    ctx.textAlign = "left";
    ctx.fillText("Jeda", cx + 26, 796);
  }
}

/* === LIVE 60fps BRIEF TICKING TIMER (Beat 09: 25:00 -> 24:59 -> 24:58) === */
export function drawTimerTickLive(ctx, elapsedSec = 0) {
  ctx.fillStyle = "#FFFFFF";
  ctx.fillRect(0, 0, SW, SH);
  drawStatusBar(ctx, false);

  // Close icon
  ctx.fillStyle = "#2E2A26";
  ctx.font = `700 34px ${FH}`;
  ctx.textAlign = "left";
  ctx.textBaseline = "middle";
  ctx.fillText("×", 34, 96);

  // Phase badge pill
  roundRect(ctx, SW / 2 - 126, 152, 252, 44, 22);
  ctx.fillStyle = "#FFF3E0";
  ctx.fill();
  ctx.fillStyle = "#E67700";
  ctx.font = `700 18px ${FH}`;
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  ctx.fillText("●  FOKUS • SESI 1/6", SW / 2, 174);

  // Title
  ctx.fillStyle = "#1E1D24";
  ctx.font = `700 31px ${FH}`;
  ctx.fillText("Membuat Konten Video", SW / 2, 244);

  // Circular countdown ring with live sweeping arc + glowing dot
  const cx = SW / 2, cy = 486, r = 148;
  ctx.lineWidth = 22;
  ctx.strokeStyle = "#F0F1F5";
  ctx.beginPath();
  ctx.arc(cx, cy, r, 0, Math.PI * 2);
  ctx.stroke();

  const tick = Math.min(2, Math.max(0, Math.floor(elapsedSec * 1.9)));
  const frac = Math.min(1, 0.04 + Math.max(0, elapsedSec) * 0.14);
  const startA = -Math.PI / 2;
  const endA = startA + Math.PI * 2 * frac;

  ctx.strokeStyle = "#FF9800";
  ctx.lineCap = "round";
  ctx.beginPath();
  ctx.arc(cx, cy, r, startA, endA);
  ctx.stroke();

  // Glowing indicator dot on arc head
  const dx = cx + Math.cos(endA) * r;
  const dy = cy + Math.sin(endA) * r;
  ctx.save();
  ctx.fillStyle = "rgba(255,152,0,0.32)";
  ctx.beginPath();
  ctx.arc(dx, dy, 20, 0, Math.PI * 2);
  ctx.fill();
  ctx.fillStyle = "#FFFFFF";
  ctx.beginPath();
  ctx.arc(dx, dy, 10, 0, Math.PI * 2);
  ctx.fill();
  ctx.lineWidth = 4;
  ctx.strokeStyle = "#F57C00";
  ctx.stroke();
  ctx.restore();

  // Ticking time digits: 25:00 -> 24:59 -> 24:58
  const labels = ["25:00", "24:59", "24:58"];
  const totals = ["Total sisa 03:00:00", "Total sisa 02:59:59", "Total sisa 02:59:58"];
  ctx.fillStyle = "#1E1D24";
  ctx.font = `700 76px ${FH}`;
  ctx.fillText(labels[tick], cx, 474);
  ctx.fillStyle = "#64748B";
  ctx.font = `700 18px ${FB}`;
  ctx.fillText(totals[tick], cx, 532);

  // Subtle status chip
  roundRect(ctx, cx - 88, 566, 176, 36, 18);
  ctx.fillStyle = "rgba(255,152,0,0.14)";
  ctx.fill();
  ctx.fillStyle = "#D96B00";
  ctx.font = `700 15.5px ${FH}`;
  ctx.fillText("TIMER BERJALAN", cx, 584);

  // Pulsing Pause button matching real DailyTimerPage
  const pulse = 0.5 + 0.5 * Math.sin(elapsedSec * 9.0);
  ctx.save();
  ctx.shadowColor = `rgba(245,124,0,${0.20 + pulse * 0.16})`;
  ctx.shadowBlur = 18 + pulse * 8;
  ctx.shadowOffsetY = 6;
  roundRect(ctx, 84, 756, SW - 168, 84, 42);
  ctx.fillStyle = orangeBtnGrad(ctx, 84, 756, SW - 168, 84);
  ctx.fill();
  ctx.restore();

  // Pause bars + label
  ctx.fillStyle = "#FFFFFF";
  roundRect(ctx, cx - 54, 782, 8, 32, 4);
  ctx.fill();
  roundRect(ctx, cx - 38, 782, 8, 32, 4);
  ctx.fill();
  ctx.font = `700 26px ${FH}`;
  ctx.textAlign = "left";
  ctx.fillText("Jeda", cx - 12, 798);
}
