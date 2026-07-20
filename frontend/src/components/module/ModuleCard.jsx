/**
 * Module Card.
 *
 * Displays and edits a course module.
 */

import { useEffect, useState } from "react";
import { media } from "../../utils/media";

import {
    Alert,
    Box,
    Button,
    Card,
    CardContent,
    Chip,
    Stack,
    TextField,
    Typography,
} from "@mui/material";

import ReactMarkdown from "react-markdown";

import {
    deleteModule,
    updateModule,
} from "../../api/courseApi";

export default function ModuleCard({

    module,

    onUpdated,

}) {

    const [title, setTitle] = useState("");

    const [description, setDescription] = useState("");

    const [saving, setSaving] = useState(false);

    const [removing, setRemoving] = useState(false);

    const [success, setSuccess] = useState(false);

    useEffect(() => {

        setTitle(module.title);

        setDescription(module.description);

    }, [module]);

    async function handleSave() {

        try {

            setSaving(true);

            const response = await updateModule(

                module.id,

                {

                    title,

                    description,

                }

            );

            onUpdated(response.data.data);

            setSuccess(true);

        }

        finally {

            setSaving(false);

        }

    }

    async function handleDelete() {

        if (

            !window.confirm(

                "Delete this module?"

            )

        ) {

            return;

        }

        try {

            setRemoving(true);

            const response = await deleteModule(

                module.id

            );

            onUpdated(response.data.data);

        }

        finally {

            setRemoving(false);

        }

    }

    return (

        <Card sx={{ mt:3 }}>
            <CardContent>
                <Stack
                    direction="row"
                    justifyContent="space-between"
                    alignItems="center"
                >
                    <Typography variant="h6">
                        Module {module.order}
                    </Typography>

                    <Chip
                        label={module.status}
                        color="primary"
                    />
                </Stack>

                {
                    success && (
                        <Alert
                            severity="success"
                            sx={{ mt:2 }}
                        >
                            Module updated.
                        </Alert>
                    )
                }

                <TextField
                    fullWidth
                    label="Title"
                    sx={{ mt:2 }}
                    value={title}
                    onChange={(e)=>setTitle(e.target.value)}
                />
                <TextField
                    fullWidth
                    multiline
                    minRows={3}
                    sx={{ mt:2 }}
                    label="Description"
                    value={description}
                    onChange={(e)=>setDescription(e.target.value)}
                />

                <Box
                    sx={{
                        mt:2,
                        display:"flex",
                        gap:2,
                    }}

                >
                    <Button
                        variant="contained"
                        onClick={handleSave}
                        disabled={saving}
                    >
                        Save
                    </Button>

                    <Button
                        color="error"
                        variant="outlined"
                        onClick={handleDelete}
                        disabled={removing}
                    >
                        Delete
                    </Button>
                </Box>

                {
                    module.content && (
                        <Box sx={{ mt:4 }}>
                            <Typography
                                variant="h6"
                                gutterBottom
                            >
                                Generated Content
                            </Typography>
                            <ReactMarkdown>
                                {module.content}
                            </ReactMarkdown>
                        </Box>
                    )
                }

                {
                    module.pdf_file && (
                        <Button
                            sx={{ mt:2 }}
                            href={media(module.pdf_file)}
                            target="_blank"
                        >
                            Download PDF
                        </Button>
                    )
                }

                {
                    module.image_file && (
                        <Box sx={{ mt:3 }}>
                            <img
                                src={media(module.image_file)}
                                alt={module.title}
                                width="100%"
                            />
                        </Box>
                    )
                }

                {
                    module.audio_file && (
                        <Box sx={{ mt:3 }}>
                            <audio
                                controls
                                src={media(module.audio_file)}
                            />
                        </Box>
                    )
                }
            </CardContent>
        </Card>
    );
}