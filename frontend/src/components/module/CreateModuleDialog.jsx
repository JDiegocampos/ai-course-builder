/**
 * Create Module Dialog.
 *
 * Displays a modal dialog that allows the user
 * to create a new module inside the current course.
 */

import { useState } from "react";

import {
    Button,
    Dialog,
    DialogActions,
    DialogContent,
    DialogTitle,
    TextField,
} from "@mui/material";

import { createModule } from "../../api/courseApi";

export default function CreateModuleDialog({
    courseId,
    onCreated,

}) {

    const [open, setOpen] = useState(false);
    const [title, setTitle] = useState("");
    const [description, setDescription] = useState("");
    const [loading, setLoading] = useState(false);

    function resetForm() {
        setTitle("");
        setDescription("");

    }

    async function handleCreate() {

        try {
            setLoading(true);

            const response = await createModule(
                courseId,

                {
                    title,
                    description,
                }
            );

            onCreated(response.data.data);
            resetForm();
            setOpen(false);
        }

        finally {
            setLoading(false);

        }
    }

    return (

        <>
            <Button
                variant="contained"
                onClick={() => setOpen(true)}
            >
                Add Module
            </Button>

            <Dialog
                open={open}
                onClose={() => setOpen(false)}
                fullWidth
                maxWidth="sm"
            >

                <DialogTitle>
                    New Module
                </DialogTitle>

                <DialogContent>

                    <TextField
                        margin="normal"
                        fullWidth
                        label="Module title"
                        value={title}

                        onChange={(e)=>
                            setTitle(e.target.value)

                        }
                    />

                    <TextField
                        margin="normal"
                        fullWidth
                        multiline
                        minRows={4}
                        label="Module description"
                        value={description}

                        onChange={(e)=>
                            setDescription(e.target.value)
                        }
                    />
                </DialogContent>

                <DialogActions>
                    <Button
                        onClick={() => setOpen(false)}
                    >
                        Cancel
                    </Button>

                    <Button
                        variant="contained"
                        disabled={loading}
                        onClick={handleCreate}
                    >
                        Create
                    </Button>
                </DialogActions>
            </Dialog>
        </>
    );
}