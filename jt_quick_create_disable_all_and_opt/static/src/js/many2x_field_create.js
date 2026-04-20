/** @odoo-module */
import { patch } from '@web/core/utils/patch';
import { Many2XAutocomplete } from "@web/views/fields/relational_utils";

patch(Many2XAutocomplete.prototype, {
    async suggest(request, lock) {
        const suggestions = [];
        let records = null;

        if (request.length < this.props.searchThreshold) {
            if (this.addStartTypingSuggestion({ request, records })) {
                suggestions.push(this.buildStartTypingSuggestion());
            }
        } else {
            records = await lock(this.search(request));
            if (records.length) {
                for (const record of records) {
                    suggestions.push(this.buildRecordSuggestion(request, record));
                }
            } else if (this.addNoRecordsSuggestion({ request, records })) {
                suggestions.push(this.buildNoRecordsSuggestion());
            }
        }

        // Check if the specific relation model is restricted
        const isRestricted = await this.orm.call("res.users", "is_quick_create_restricted", [this.props.resModel]);

        for (const action of this.actionSuggestions) {
            const isCreateAction = ["bound buildCreateSuggestion", "bound buildCreateEditSuggestion"].includes(action.build.name);
            const enabled = action.enabled ?? (() => true);

            if (enabled({ request, records })) {
                if (isCreateAction && isRestricted) {
                    continue;
                }
                suggestions.push(action.build(request));
            }
        }
        return suggestions;
    }
});