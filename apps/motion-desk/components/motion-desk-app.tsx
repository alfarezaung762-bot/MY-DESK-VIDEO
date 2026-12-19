"use client";

import { useCallback, useEffect, useState } from "react";
import type { CatalogResponse, HealthResponse, Project, ProjectDetail } from "@mydesk/contracts";
import { ApiError, apiRequest, errorMessage } from "@/lib/api";
import type { Notify, NotifyTone } from "@/lib/ui-types";
import { Dashboard } from "./dashboard";
import { Workspace } from "./workspace";

type View = { kind: "dashboard" } | { kind: "project"; id: string };

interface ToastState {
  id: number;
  message: string;
  tone: NotifyTone;
}

function LoadingView({ label = "Menghubungkan ke worker lokal..." }: { label?: string }) {
  return (
    <div className="screen-center">
      <div className="panel loading-card" role="status" aria-live="polite">
        <span className="spinner" aria-hidden="true" />
        <div>
          <strong>{label}</strong>
          <small>Memeriksa katalog, runtime, dan proyek lokal di 127.0.0.1:4310</small>
        </div>
      </div>
    </div>
  );
}

function OfflineView({
  message,
  retrying,
  onRetry,
}: {
  message: string;
  retrying: boolean;
  onRetry: () => void;
}) {
  return (
    <div className="screen-center">
      <section className="panel offline-card" aria-labelledby="offline-title">
        <span className="offline-badge">Worker belum tersambung</span>
        <h1 id="offline-title">
          Motion Desk butuh worker lokal di <code>127.0.0.1:4310</code>
        </h1>
        <p className="offline-message">{message}</p>
        <ol className="offline-steps">
          <li>
            <strong>Pasang dependency workspace</strong>
            <code>pnpm install</code>
          </li>
          <li>
            <strong>Jalankan worker + UI</strong>
            <code>pnpm dev</code>
            <span>
              lalu buka <code>http://127.0.0.1:3000</code>
            </span>
          </li>
          <li>
            <strong>Atau jalankan terpisah di dua terminal</strong>
            <code>pnpm dev:worker</code>
            <code>pnpm dev:ui</code>
          </li>
        </ol>
        <div className="offline-actions">
          <button type="button" className="btn btn-primary" onClick={onRetry} disabled={retrying}>
            {retrying ? "Mencoba lagi..." : "Coba sambungkan lagi"}
          </button>
          <span className="field-hint">Halaman ini mencoba ulang otomatis tiap ±3,5 detik.</span>
        </div>
      </section>
    </div>
  );
}

export function MotionDeskApp() {
  const [health, setHealth] = useState<HealthResponse | null>(null);
  const [catalog, setCatalog] = useState<CatalogResponse | null>(null);
  const [projects, setProjects] = useState<Project[]>([]);
  const [detail, setDetail] = useState<ProjectDetail | null>(null);
  const [view, setView] = useState<View>({ kind: "dashboard" });
  const [offline, setOffline] = useState<string | null>(null);
  const [openingId, setOpeningId] = useState<string | null>(null);
  const [refreshing, setRefreshing] = useState(false);
  const [retrying, setRetrying] = useState(false);
  const [reloading, setReloading] = useState(false);
  const [toast, setToast] = useState<ToastState | null>(null);

  const notify = useCallback<Notify>((message, tone = "info") => {
    setToast({ id: Date.now() + Math.random(), message, tone });
  }, []);

  useEffect(() => {
    if (!toast) return;
    const timer = window.setTimeout(
      () => setToast((prev) => (prev && prev.id === toast.id ? null : prev)),
      toast.tone === "error" ? 6500 : 4200,
    );
    return () => window.clearTimeout(timer);
  }, [toast]);

  const refreshCore = useCallback(async (): Promise<boolean> => {
    try {
      const [healthData, catalogData, list] = await Promise.all([
        apiRequest<HealthResponse>("/health"),
        apiRequest<CatalogResponse>("/api/catalog"),
        apiRequest<{ projects: Project[] }>("/api/projects"),
      ]);
      setHealth(healthData);
      setCatalog(catalogData);
      setProjects(list.projects);
      setOffline(null);
      return true;
    } catch (error) {
      setOffline(errorMessage(error));
      return false;
    }
  }, []);

  useEffect(() => {
    let alive = true;
    void (async () => {
      await refreshCore();
      if (!alive) return;
    })();
    return () => {
      alive = false;
    };
  }, [refreshCore]);

  // While offline, retry quietly so the UI recovers when the worker starts.
  useEffect(() => {
    if (!offline) return;
    const timer = window.setInterval(() => {
      void refreshCore();
    }, 3500);
    return () => window.clearInterval(timer);
  }, [offline, refreshCore]);

  const openProject = useCallback(
    async (id: string) => {
      setOpeningId(id);
      try {
        const projectDetail = await apiRequest<ProjectDetail>(
          `/api/projects/${encodeURIComponent(id)}`,
        );
        setDetail(projectDetail);
        setView({ kind: "project", id });
        window.scrollTo({ top: 0, behavior: "smooth" });
      } catch (error) {
        notify(errorMessage(error), "error");
        if (error instanceof ApiError && error.status === 404) void refreshCore();
      } finally {
        setOpeningId(null);
      }
    },
    [notify, refreshCore],
  );

  const goDashboard = useCallback(() => {
    setView({ kind: "dashboard" });
    setDetail(null);
    void refreshCore();
    window.scrollTo({ top: 0, behavior: "smooth" });
  }, [refreshCore]);

  const handleCreated = useCallback(
    (project: Project) => {
      setProjects((prev) => [project, ...prev.filter((item) => item.id !== project.id)]);
      void openProject(project.id);
    },
    [openProject],
  );

  const handleProjectUpdated = useCallback((updated: Project) => {
    setDetail((prev) =>
      prev && prev.project.id === updated.id ? { ...prev, project: updated } : prev,
    );
    setProjects((prev) =>
      [updated, ...prev.filter((item) => item.id !== updated.id)].sort((a, b) =>
        b.updatedAt.localeCompare(a.updatedAt),
      ),
    );
  }, []);

  const refreshDetail = useCallback(async () => {
    if (view.kind !== "project") return;
    const id = view.id;
    setRefreshing(true);
    try {
      const projectDetail = await apiRequest<ProjectDetail>(
        `/api/projects/${encodeURIComponent(id)}`,
      );
      setDetail(projectDetail);
      void refreshCore();
      notify("Data proyek disegarkan.", "success");
    } catch (error) {
      notify(errorMessage(error), "error");
      if (error instanceof ApiError && error.status === 404) goDashboard();
    } finally {
      setRefreshing(false);
    }
  }, [goDashboard, notify, refreshCore, view]);

  async function handleReload() {
    setReloading(true);
    try {
      const ok = await refreshCore();
      if (!ok) {
        notify("Worker lokal belum dapat dihubungi.", "error");
        return;
      }
      if (view.kind === "project") {
        try {
          const projectDetail = await apiRequest<ProjectDetail>(
            `/api/projects/${encodeURIComponent(view.id)}`,
          );
          setDetail(projectDetail);
        } catch (error) {
          notify(errorMessage(error), "error");
          if (error instanceof ApiError && error.status === 404) goDashboard();
          return;
        }
      }
      notify("Data lokal dimuat ulang.", "success");
    } finally {
      setReloading(false);
    }
  }

  async function retryConnection() {
    setRetrying(true);
    try {
      await refreshCore();
    } finally {
      setRetrying(false);
    }
  }

  const online = Boolean(health && catalog && !offline);
  const connectionLabel = online
    ? "Worker lokal aktif"
    : offline
      ? "Worker terputus"
      : "Menghubungkan...";
  const connectionClass = online ? "is-online" : offline ? "is-offline" : "is-connecting";

  return (
    <div className="app-shell">
      <header className="topbar">
        <div className="topbar-inner">
          <button
            type="button"
            className="brand"
            onClick={goDashboard}
            aria-label="Motion Desk — kembali ke dashboard"
          >
            <span className="brand-mark" aria-hidden="true">
              <svg viewBox="0 0 24 24" width="20" height="20">
                <rect x="3" y="7" width="3" height="10" rx="1.5" fill="currentColor" />
                <rect x="8" y="4" width="3" height="16" rx="1.5" fill="currentColor" opacity="0.65" />
                <path
                  d="M13.6 8.1v7.8a1 1 0 0 0 1.52.85l5.8-3.7a1 1 0 0 0 0-1.7l-5.8-3.7a1 1 0 0 0-1.52.85Z"
                  fill="currentColor"
                />
              </svg>
            </span>
            <span className="brand-text">
              <strong>Motion Desk</strong>
              <small>MY-DESK-VIDEO</small>
            </span>
          </button>

          <div className="topbar-actions">
            <span
              className={`conn-pill ${connectionClass}`}
              title={
                online && health
                  ? `Worker lokal aktif · data: ${health.dataDir}`
                  : offline ?? "Menghubungkan ke worker lokal..."
              }
            >
              <span className="conn-dot" aria-hidden="true" />
              {connectionLabel}
            </span>
            {view.kind === "project" ? (
              <button type="button" className="btn btn-ghost btn-small" onClick={goDashboard}>
                Dashboard
              </button>
            ) : null}
            <button
              type="button"
              className="btn btn-ghost btn-small"
              onClick={() => void handleReload()}
              disabled={reloading}
            >
              {reloading ? "Memuat..." : "Muat ulang"}
            </button>
          </div>
        </div>
      </header>

      <main className="app-main">
        {!health || !catalog ? (
          offline ? (
            <OfflineView message={offline} retrying={retrying} onRetry={() => void retryConnection()} />
          ) : (
            <LoadingView />
          )
        ) : view.kind === "project" && detail ? (
          <>
            {offline ? (
              <div className="offline-banner" role="alert">
                Koneksi ke worker lokal terputus. Data yang tampil tetap ada, tetapi perubahan dan render
                akan gagal sampai worker aktif kembali.
              </div>
            ) : null}
            <Workspace
              key={detail.project.id}
              detail={detail}
              catalog={catalog}
              setDetail={setDetail}
              onProjectUpdated={handleProjectUpdated}
              onRefresh={refreshDetail}
              refreshing={refreshing}
              onBack={goDashboard}
              notify={notify}
            />
          </>
        ) : view.kind === "project" ? (
          <LoadingView label="Membuka proyek..." />
        ) : (
          <>
            {offline ? (
              <div className="offline-banner" role="alert">
                Koneksi ke worker lokal terputus. Menunggu worker aktif kembali...
              </div>
            ) : null}
            <Dashboard
              health={health}
              catalog={catalog}
              projects={projects}
              openingId={openingId}
              onOpenProject={(id) => void openProject(id)}
              onCreated={handleCreated}
              notify={notify}
            />
          </>
        )}
      </main>

      <footer className="app-footer">
        <span>Local-first · tanpa API key · tanpa LLM di runtime · tanpa watermark</span>
        <span className="footer-path" title={health?.dataDir ?? "Folder data lokal proyek"}>
          {health ? `Data: ${health.dataDir}` : "Worker: http://127.0.0.1:4310"}
        </span>
      </footer>

      {toast ? (
        <div
          className={`toast toast-${toast.tone}`}
          role={toast.tone === "error" ? "alert" : "status"}
          aria-live={toast.tone === "error" ? "assertive" : "polite"}
        >
          <span className="toast-icon" aria-hidden="true">
            {toast.tone === "success" ? "✓" : toast.tone === "error" ? "!" : "i"}
          </span>
          <span className="toast-message">{toast.message}</span>
          <button
            type="button"
            className="toast-close"
            onClick={() => setToast(null)}
            aria-label="Tutup notifikasi"
          >
            ×
          </button>
        </div>
      ) : null}
    </div>
  );
}