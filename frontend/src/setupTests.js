// jsdom lacks ResizeObserver, required by recharts' ResponsiveContainer
globalThis.ResizeObserver = class {
  observe() {}
  unobserve() {}
  disconnect() {}
};
