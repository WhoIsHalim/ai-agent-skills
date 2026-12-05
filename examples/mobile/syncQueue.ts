// Local-first writes with a queue that flushes on reconnect. The rule that keeps
// this honest: the UI never waits for the network, and the conflict rule is one
// the interface can explain to the user.
export type Mutation =
  | { kind: "create"; id: string; body: Record<string, unknown>; version: 0 }
  | { kind: "update"; id: string; body: Record<string, unknown>; version: number }
  | { kind: "delete"; id: string; version: number };

export type Queue = { pending: Mutation[]; flush: () => Promise<void> };

type Send = (mutation: Mutation) => Promise<{ version: number } | { conflict: true; serverVersion: number }>;

// Queue in order, stop on the first failure, and never drop a mutation silently.
export function createQueue(send: Send, store: { setVersion(id: string, v: number): void }): Queue {
  const pending: Mutation[] = [];
  let running = false;

  async function flush(): Promise<void> {
    if (running) return;
    running = true;
    try {
      while (pending.length > 0) {
        const next = pending[0];
        const result = await send(next);
        if ("conflict" in result) {
          // Last write does not silently win: the user sees the other version and
          // chooses. Keeping the mutation queued is what makes that possible.
          throw new Error(`conflict on ${next.id} at server version ${result.serverVersion}`);
        }
        store.setVersion(next.id, result.version);
        pending.shift();
      }
    } finally {
      running = false;
    }
  }

  return { pending, flush };
}
