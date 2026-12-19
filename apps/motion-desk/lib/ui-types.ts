export type NotifyTone = "info" | "success" | "error";

export type Notify = (message: string, tone?: NotifyTone) => void;
