// Minimal declarations so this file type-checks without node_modules.
// In a real app these come from react-native's own types.
declare module "react" {
  export function memo<T>(component: T): T;
  export function useCallback<T>(fn: T, deps: unknown[]): T;
  export function useRef<T>(value: T): { current: T };
  export function useEffect(fn: () => void | (() => void), deps?: unknown[]): void;
}
declare module "react/jsx-runtime" {
  export const jsx: any;
  export const jsxs: any;
  export const Fragment: any;
}
declare module "react-native" {
  export const FlatList: any;
  export const View: any;
  export const Text: any;
  export const Image: any;
  export const ActivityIndicator: any;
  export const PixelRatio: { get(): number };
  export const Platform: { OS: string };
}
