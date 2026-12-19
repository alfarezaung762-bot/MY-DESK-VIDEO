import { z } from "zod";

/* ------------------------------------------------------------------ */
/* Primitives                                                          */
/* ------------------------------------------------------------------ */

export const ASPECT_RATIOS = ["9:16", "16:9"] as const;
export const AspectRatioSchema = z.enum(ASPECT_RATIOS);
export type AspectRatio = z.infer<typeof AspectRatioSchema>;

export const RESOLUTIONS = ["720p", "1080p"] as const;
export const ResolutionSchema = z.enum(RESOLUTIONS);
export type Resolution = z.infer<typeof ResolutionSchema>;

export const FPS_VALUES = [30, 60] as const;
export const FpsSchema = z.union([z.literal(30), z.literal(60)]);
export type Fps = z.infer<typeof FpsSchema>;

export const ENGINE_IDS = ["hyperframes", "remotion", "threejs-playwright-ffmpeg"] as const;
export const EngineIdSchema = z.enum(ENGINE_IDS);
export type EngineId = z.infer<typeof EngineIdSchema>;

export const AUDIO_MODES = ["none", "user-recording", "tts-local", "edge-tts-online"] as const;
export const AudioModeSchema = z.enum(AUDIO_MODES);
export type AudioMode = z.infer<typeof AudioModeSchema>;

export const LANGUAGES = ["id-ID", "en-US", "other"] as const;
export const LanguageSchema = z.enum(LANGUAGES);
export type Language = z.infer<typeof LanguageSchema>;

export const LIFECYCLE_STATUSES = ["candidate", "audited", "prototype", "verified", "planned"] as const;
export const LifecycleStatusSchema = z.enum(LIFECYCLE_STATUSES);
export type LifecycleStatus = z.infer<typeof LifecycleStatusSchema>;

/* ------------------------------------------------------------------ */
/* Catalog                                                             */
/* ------------------------------------------------------------------ */

export const StyleTokensSchema = z.object({
  background: z.string(),
  surface: z.string(),
  accent: z.string(),
  accentSecondary: z.string(),
  ink: z.string(),
  muted: z.string(),
  fontFamily: z.string(),
  cornerRadius: z.number().nonnegative(),
  motion: z.string(),
});
export type StyleTokens = z.infer<typeof StyleTokensSchema>;

export const StylePackSchema = z
  .object({
    formatVersion: z.literal(1),
    id: z.string().min(1),
    name: z.string().min(1),
    aliases: z.array(z.string()).default([]),
    category: z.literal("style-pack"),
    status: LifecycleStatusSchema,
    version: z.string().min(1),
    license: z.string().min(1),
    summary: z.string().min(1),
    engines: z.array(EngineIdSchema),
    ratios: z.array(AspectRatioSchema),
    defaultRatio: AspectRatioSchema,
    languages: z.array(LanguageSchema),
    requiresPaidService: z.boolean().default(false),
    defaultEnabled: z.boolean().default(true),
    tokens: StyleTokensSchema,
  })
  .strict();
export type StylePack = z.infer<typeof StylePackSchema>;

export const EngineManifestSchema = z
  .object({
    id: EngineIdSchema,
    name: z.string().min(1),
    role: z.enum(["primary", "secondary", "experimental"]),
    runtimeDir: z.string().min(1),
    status: LifecycleStatusSchema,
    license: z.string().min(1),
    summary: z.string().min(1),
    entryFile: z.string().nullable().default(null),
  })
  .strict();
export type EngineManifest = z.infer<typeof EngineManifestSchema>;

export const EnginesFileSchema = z
  .object({
    formatVersion: z.literal(1),
    engines: z.array(EngineManifestSchema),
  })
  .strict();

export const CompatibilityEntrySchema = z
  .object({
    styleId: z.string().min(1),
    engine: EngineIdSchema,
    status: LifecycleStatusSchema,
    enabled: z.boolean(),
    reason: z.string().optional(),
  })
  .strict();
export type CompatibilityEntry = z.infer<typeof CompatibilityEntrySchema>;

export const CompatibilityFileSchema = z
  .object({
    formatVersion: z.literal(1),
    combinations: z.array(CompatibilityEntrySchema),
  })
  .strict();

export const CatalogEngineSchema = EngineManifestSchema.extend({
  runtimeReady: z.boolean(),
  runtimeNote: z.string(),
});
export type CatalogEngine = z.infer<typeof CatalogEngineSchema>;

export const CatalogStyleSchema = StylePackSchema.extend({
  enabledEngines: z.array(EngineIdSchema),
  available: z.boolean(),
});
export type CatalogStyle = z.infer<typeof CatalogStyleSchema>;

export const CatalogResponseSchema = z.object({
  generatedAt: z.string(),
  styles: z.array(CatalogStyleSchema),
  engines: z.array(CatalogEngineSchema),
});
export type CatalogResponse = z.infer<typeof CatalogResponseSchema>;

/* ------------------------------------------------------------------ */
/* Projects                                                            */
/* ------------------------------------------------------------------ */

export const AudioAssetSchema = z.object({
  filename: z.string().min(1),
  originalName: z.string().min(1),
  mimeType: z.string().min(1),
  sizeBytes: z.number().int().nonnegative(),
  durationSec: z.number().nonnegative().nullable(),
  uploadedAt: z.string(),
});
export type AudioAsset = z.infer<typeof AudioAssetSchema>;

export const ProjectSchema = z.object({
  formatVersion: z.literal(1),
  id: z.string().min(3),
  title: z.string().min(1),
  styleId: z.string().min(1),
  engine: EngineIdSchema,
  aspectRatio: AspectRatioSchema,
  targetResolution: ResolutionSchema,
  targetFps: FpsSchema,
  durationSec: z.number().min(1).max(3600),
  language: LanguageSchema,
  script: z.string(),
  audioMode: AudioModeSchema,
  audio: AudioAssetSchema.nullable(),
  createdAt: z.string(),
  updatedAt: z.string(),
});
export type Project = z.infer<typeof ProjectSchema>;

export const CreateProjectInputSchema = z
  .object({
    title: z.string().trim().min(1, "Judul wajib diisi").max(80, "Judul maksimal 80 karakter").default("Video baru"),
    styleId: z.string().min(1).default("flat-explainer"),
    engine: EngineIdSchema.default("hyperframes"),
    aspectRatio: AspectRatioSchema.default("9:16"),
    targetResolution: ResolutionSchema.default("1080p"),
    targetFps: FpsSchema.default(60),
    durationSec: z.number().min(3, "Durasi minimal 3 detik").max(300, "Durasi maksimal 300 detik").default(15),
    language: LanguageSchema.default("id-ID"),
    script: z.string().max(20000, "Naskah maksimal 20.000 karakter").default(""),
  })
  .strict();
export type CreateProjectInput = z.infer<typeof CreateProjectInputSchema>;
export type CreateProjectInputRaw = z.input<typeof CreateProjectInputSchema>;

export const UpdateProjectInputSchema = z
  .object({
    title: z.string().trim().min(1, "Judul wajib diisi").max(80, "Judul maksimal 80 karakter").optional(),
    styleId: z.string().min(1).optional(),
    engine: EngineIdSchema.optional(),
    aspectRatio: AspectRatioSchema.optional(),
    targetResolution: ResolutionSchema.optional(),
    targetFps: FpsSchema.optional(),
    durationSec: z.number().min(3, "Durasi minimal 3 detik").max(300, "Durasi maksimal 300 detik").optional(),
    language: LanguageSchema.optional(),
    script: z.string().max(20000, "Naskah maksimal 20.000 karakter").optional(),
    audioMode: AudioModeSchema.optional(),
  })
  .strict();
export type UpdateProjectInput = z.infer<typeof UpdateProjectInputSchema>;

/* ------------------------------------------------------------------ */
/* Revision requests (timestamp-specific)                              */
/* ------------------------------------------------------------------ */

export const REVISION_SCOPES = ["all", "visual", "motion", "text", "audio"] as const;
export const RevisionScopeSchema = z.enum(REVISION_SCOPES);
export type RevisionScope = z.infer<typeof RevisionScopeSchema>;

export const REVISION_STATUSES = ["open", "resolved"] as const;
export const RevisionStatusSchema = z.enum(REVISION_STATUSES);
export type RevisionStatus = z.infer<typeof RevisionStatusSchema>;

export const CreateRevisionInputSchema = z
  .object({
    timestampSec: z.number().min(0, "Timestamp tidak boleh negatif").max(3600, "Timestamp maksimal 3600 detik"),
    note: z.string().trim().min(1, "Catatan revisi wajib diisi").max(1000, "Catatan maksimal 1000 karakter"),
    scope: RevisionScopeSchema.default("all"),
  })
  .strict();
export type CreateRevisionInput = z.infer<typeof CreateRevisionInputSchema>;
export type CreateRevisionInputRaw = z.input<typeof CreateRevisionInputSchema>;

export const UpdateRevisionInputSchema = z.object({ status: RevisionStatusSchema }).strict();
export type UpdateRevisionInput = z.infer<typeof UpdateRevisionInputSchema>;

export const RevisionRequestSchema = z.object({
  id: z.string().min(1),
  timestampSec: z.number().min(0),
  note: z.string().min(1),
  scope: RevisionScopeSchema,
  status: RevisionStatusSchema,
  createdAt: z.string(),
});
export type RevisionRequest = z.infer<typeof RevisionRequestSchema>;

export const RevisionListSchema = z.array(RevisionRequestSchema);

/* ------------------------------------------------------------------ */
/* Render jobs & QA                                                    */
/* ------------------------------------------------------------------ */

export const RENDER_MODES = ["smoke"] as const;
export const RenderModeSchema = z.enum(RENDER_MODES);
export type RenderMode = z.infer<typeof RenderModeSchema>;

export const JOB_STATUSES = ["queued", "running", "succeeded", "failed"] as const;
export const JobStatusSchema = z.enum(JOB_STATUSES);
export type JobStatus = z.infer<typeof JobStatusSchema>;

export const MediaProbeSchema = z.object({
  durationSec: z.number().nullable(),
  width: z.number().int().nullable(),
  height: z.number().int().nullable(),
  fps: z.number().nullable(),
  videoCodec: z.string().nullable(),
  audioCodec: z.string().nullable(),
  sizeBytes: z.number().int().nonnegative(),
  bitRate: z.number().nullable(),
});
export type MediaProbe = z.infer<typeof MediaProbeSchema>;

export const QaReportSchema = z.object({
  probe: MediaProbeSchema,
  contactSheet: z.string().nullable(),
  warnings: z.array(z.string()),
  checkedAt: z.string(),
});
export type QaReport = z.infer<typeof QaReportSchema>;

export const RenderJobSchema = z.object({
  id: z.string().min(1),
  projectId: z.string().min(1),
  engine: EngineIdSchema,
  styleId: z.string().min(1),
  mode: RenderModeSchema,
  status: JobStatusSchema,
  createdAt: z.string(),
  startedAt: z.string().nullable(),
  finishedAt: z.string().nullable(),
  outputFile: z.string().nullable(),
  outputUrl: z.string().nullable(),
  contactSheetUrl: z.string().nullable(),
  qa: QaReportSchema.nullable(),
  error: z.string().nullable(),
  logs: z.string(),
});
export type RenderJob = z.infer<typeof RenderJobSchema>;

export const ProjectDetailSchema = z.object({
  project: ProjectSchema,
  revisions: RevisionListSchema,
  jobs: z.array(RenderJobSchema),
});
export type ProjectDetail = z.infer<typeof ProjectDetailSchema>;

/* ------------------------------------------------------------------ */
/* Worker health                                                       */
/* ------------------------------------------------------------------ */

export const ToolStatusSchema = z.object({
  name: z.string(),
  available: z.boolean(),
  version: z.string().nullable(),
});
export type ToolStatus = z.infer<typeof ToolStatusSchema>;

export const RuntimeStatusSchema = z.object({
  engine: EngineIdSchema,
  ready: z.boolean(),
});
export type RuntimeStatus = z.infer<typeof RuntimeStatusSchema>;

export const HealthResponseSchema = z.object({
  ok: z.literal(true),
  service: z.literal("motion-desk-local-worker"),
  version: z.string(),
  time: z.string(),
  uptimeSec: z.number(),
  dataDir: z.string(),
  tools: z.object({
    ffmpeg: ToolStatusSchema,
    ffprobe: ToolStatusSchema,
  }),
  runtimes: z.array(RuntimeStatusSchema),
});
export type HealthResponse = z.infer<typeof HealthResponseSchema>;
