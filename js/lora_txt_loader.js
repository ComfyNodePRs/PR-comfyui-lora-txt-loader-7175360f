import { app } from "../../scripts/app.js";

app.registerExtension({
    name: "LoRATxtLoader.AutoFill",

    async beforeRegisterNodeDef(nodeType, nodeData) {
        if (nodeData.name !== "LoRATxtLoader") return;

        const onNodeCreated = nodeType.prototype.onNodeCreated;

        nodeType.prototype.onNodeCreated = function () {
            onNodeCreated?.apply(this, arguments);

            const loraWidget   = this.widgets.find(w => w.name === "lora_name");
            const promptWidget = this.widgets.find(w => w.name === "positive_prompt");

            if (!loraWidget || !promptWidget) return;

            // ---- 保留用户手动拉伸尺寸：只扩大，不缩小 ----
            const fitSize = () => {
                const computed = this.computeSize();
                const w = Math.max(this.size[0], computed[0]);
                const h = Math.max(this.size[1], computed[1]);
                if (w !== this.size[0] || h !== this.size[1]) {
                    this.setSize([w, h]);
                }
                app.graph.setDirtyCanvas(true);
            };

            // ---- 工具函数：从后端取 txt 内容 ----
            const fetchTxt = async (loraName) => {
                try {
                    const res = await fetch(
                        `/lora_txt_loader/get_txt?lora_name=${encodeURIComponent(loraName)}`
                    );
                    const data = await res.json();
                    return data.txt ?? "";
                } catch (e) {
                    console.warn("[LoRATxtLoader] 获取 txt 失败", e);
                    return "";
                }
            };

            // ---- 添加 Reset 按钮 ----
            const resetBtn = this.addWidget("button", "↺ Reset from .txt", null, async () => {
                const txt = await fetchTxt(loraWidget.value);
                promptWidget.value = txt;
            });
            resetBtn.serialize = false;

            // ---- 监听 lora_name 下拉变化 ----
            let lastLoraName = null;

            const origCallback = loraWidget.callback;
            loraWidget.callback = async (value) => {
                origCallback?.call(loraWidget, value);

                if (value === lastLoraName) return;
                lastLoraName = value;

                const txt = await fetchTxt(value);
                promptWidget.value = txt;

                // 只在节点太小时扩大，不覆盖用户手动拉伸的尺寸
                fitSize();
            };

            // ---- 节点首次加载：文本框为空时自动拉取 ----
            setTimeout(async () => {
                if (promptWidget.value === "" && loraWidget.value) {
                    lastLoraName = loraWidget.value;
                    promptWidget.value = await fetchTxt(loraWidget.value);
                    fitSize();
                }
            }, 100);
        };
    },
});
